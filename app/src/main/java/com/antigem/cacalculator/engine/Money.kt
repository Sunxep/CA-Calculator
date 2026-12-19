package com.antigem.cacalculator.engine

import java.math.BigDecimal
import java.math.MathContext
import java.math.RoundingMode
import java.text.DecimalFormat
import java.text.DecimalFormatSymbols
import java.util.Locale

/** High precision used by the calculation engine. Intermediate values are never rounded to display precision. */
val ENGINE_MC: MathContext = MathContext(50, RoundingMode.HALF_UP)
val ZERO: BigDecimal = BigDecimal.ZERO
val ONE: BigDecimal = BigDecimal.ONE
val HUNDRED: BigDecimal = BigDecimal("100")

fun bd(value: String?): BigDecimal {
    if (value.isNullOrBlank()) throw CalcException("Enter a value")
    val cleaned = value.trim()
        .replace(",", "")
        .replace("\u00A0", "")
        .replace("₹", "")
        .replace(" ", "")
    return try {
        BigDecimal(cleaned)
    } catch (e: NumberFormatException) {
        throw CalcException("Invalid number: ${value.trim()}")
    }
}

fun num(value: Number): BigDecimal = BigDecimal(value.toString())

fun BigDecimal.roundTo(scale: Int): BigDecimal =
    this.setScale(scale.coerceIn(0, 12), RoundingMode.HALF_UP)

fun BigDecimal.strip(): BigDecimal =
    if (this.compareTo(ZERO) == 0) ZERO else this.stripTrailingZeros()

class CalcException(message: String) : Exception(message)

object Money {
    private val currencySymbols = mapOf(
        "INR" to "₹", "USD" to "$", "EUR" to "€", "GBP" to "£", "JPY" to "¥",
        "AED" to "د.إ", "AUD" to "A$", "CAD" to "C$", "SGD" to "S$", "BDT" to "৳",
        "PKR" to "₨", "NPR" to "₨", "CNY" to "¥", "CHF" to "CHF"
    )

    fun symbol(code: String): String = currencySymbols[code.uppercase()] ?: code

    /** Indian grouping: 1,23,456.78 · international: 123,456.78 */
    fun format(
        value: BigDecimal?,
        precision: Int = 2,
        indian: Boolean = true,
        grouping: Boolean = true
    ): String {
        if (value == null) return "—"
        val v = value.roundTo(precision)
        val negative = v.signum() < 0
        val abs = v.abs().toPlainString()
        val parts = abs.split(".")
        val intPart = parts[0]
        val frac = parts.getOrNull(1)
        val grouped = if (grouping) {
            if (indian) groupIndian(intPart) else groupInternational(intPart)
        } else intPart
        val decimals = when {
            precision == 0 -> ""
            frac == null -> "." + "0".repeat(precision)
            else -> "." + frac.padEnd(precision, '0').take(precision)
        }
        return (if (negative) "-" else "") + grouped + decimals
    }

    fun money(value: BigDecimal?, code: String, precision: Int = 2, indian: Boolean = true): String {
        if (value == null) return "—"
        val sign = if (value.signum() < 0) "-" else ""
        return sign + symbol(code) + format(value.abs(), precision, indian)
    }

    fun percent(value: BigDecimal?, precision: Int = 2): String =
        if (value == null) "—" else format(value, precision, false) + "%"

    fun compact(value: BigDecimal?, code: String, indian: Boolean = true): String {
        if (value == null) return "—"
        val a = value.abs()
        val suffix = when {
            a >= BigDecimal("10000000") -> " Cr"
            a >= BigDecimal("100000") -> if (indian) " L" else " K"
            a >= BigDecimal("1000") -> " K"
            else -> ""
        }
        val divisor = when (suffix) {
            " Cr" -> BigDecimal("10000000")
            " L" -> BigDecimal("100000")
            " K" -> if (indian) BigDecimal("1000") else BigDecimal("1000")
            else -> ONE
        }
        val scaled = if (indian && suffix == " Cr") a.divide(divisor, 2, RoundingMode.HALF_UP)
        else a.divide(divisor, if (suffix.isEmpty()) 0 else 1, RoundingMode.HALF_UP)
        return (if (value.signum() < 0) "-" else "") + symbol(code) + format(scaled, if (suffix.isEmpty()) 0 else 1, indian) + suffix
    }

    private fun groupIndian(s: String): String {
        if (s.length <= 3) return s
        val tail = s.takeLast(3)
        var head = s.dropLast(3)
        val parts = mutableListOf<String>()
        while (head.length > 2) {
            parts.add(0, head.takeLast(2))
            head = head.dropLast(2)
        }
        if (head.isNotEmpty()) parts.add(0, head)
        parts.add(tail)
        return parts.joinToString(",")
    }

    private fun groupInternational(s: String): String =
        s.reversed().chunked(3).joinToString(",") { it.reversed() }

    /** Dates are carried as a YYYYMMDD number so the expression engine can add days. */
    fun formatDate(value: BigDecimal?): String {
        if (value == null) return "—"
        val s = value.toBigInteger().toString().padStart(8, '0')
        if (s.length != 8) return s
        return try {
            val d = java.time.LocalDate.of(s.substring(0, 4).toInt(), s.substring(4, 6).toInt(), s.substring(6, 8).toInt())
            d.format(java.time.format.DateTimeFormatter.ofPattern("dd MMM yyyy", Locale.ENGLISH))
        } catch (_: Exception) { s }
    }

    /** Numbers for a plain editable text field (no grouping, no currency symbol). */
    fun editable(value: BigDecimal?): String =
        if (value == null) "" else value.strip().toPlainString()

    fun parseRatio(a: BigDecimal, b: BigDecimal): String {
        if (b.compareTo(ZERO) == 0) return "Undefined (denominator is zero)"
        val g = gcd(a.abs(), b.abs())
        if (g.compareTo(ZERO) == 0) return "0 : 0"
        return (a.divide(g, 0, RoundingMode.HALF_UP).toPlainString() + " : " +
                b.divide(g, 0, RoundingMode.HALF_UP).toPlainString())
    }

    fun gcd(a: BigDecimal, b: BigDecimal): BigDecimal {
        var x = a.abs().toBigInteger()
        var y = b.abs().toBigInteger()
        while (y != java.math.BigInteger.ZERO) {
            val t = x % y
            x = y
            y = t
        }
        return BigDecimal(x)
    }
}

/** Helper for building a working-note line with a formatted value. */
fun note(label: String, value: BigDecimal?, code: String, precision: Int, indian: Boolean): String =
    "$label = ${Money.money(value, code, precision, indian)}"

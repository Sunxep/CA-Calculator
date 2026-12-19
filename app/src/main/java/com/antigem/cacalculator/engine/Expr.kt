package com.antigem.cacalculator.engine

import java.math.BigDecimal
import java.math.RoundingMode
import kotlin.math.exp
import kotlin.math.ln
import kotlin.math.pow

/**
 * Small, dependency-free arithmetic expression evaluator for calculator definitions.
 * Supports + - * / ^, parentheses, comparisons, and a set of financial functions.
 * All arithmetic uses BigDecimal with [ENGINE_MC], so no intermediate value is rounded
 * to the display precision.
 */
class Expr(private val source: String) {
    private var pos = 0
    private lateinit var vars: Map<String, BigDecimal>

    fun eval(values: Map<String, BigDecimal>): BigDecimal {
        pos = 0
        vars = values
        val result = parseCompare()
        skipSpace()
        if (pos != source.length) fail("Unexpected character '${source[pos]}'")
        return result.strip()
    }

    private fun skipSpace() {
        while (pos < source.length && source[pos].isWhitespace()) pos++
    }

    private fun peek(): Char? {
        skipSpace()
        return source.getOrNull(pos)
    }

    private fun eat(ch: Char): Boolean {
        if (peek() == ch) { pos++; return true }
        return false
    }

    private fun match(s: String): Boolean {
        skipSpace()
        if (source.startsWith(s, pos)) { pos += s.length; return true }
        return false
    }

    private fun fail(msg: String): Nothing = throw CalcException("$msg in '$source'")

    private fun parseCompare(): BigDecimal {
        var left = parseAdd()
        while (true) {
            val op = when {
                match("<=") -> "le"
                match(">=") -> "ge"
                match("==") -> "eq"
                match("!=") -> "ne"
                match("<") -> "lt"
                match(">") -> "gt"
                else -> null
            } ?: break
            val right = parseAdd()
            val c = left.compareTo(right)
            left = when (op) {
                "lt" -> if (c < 0) ONE else ZERO
                "gt" -> if (c > 0) ONE else ZERO
                "le" -> if (c <= 0) ONE else ZERO
                "ge" -> if (c >= 0) ONE else ZERO
                "eq" -> if (c == 0) ONE else ZERO
                else -> if (c != 0) ONE else ZERO
            }
        }
        return left
    }

    private fun parseAdd(): BigDecimal {
        var left = parseMul()
        while (true) {
            when {
                eat('+') -> left = left.add(parseMul(), ENGINE_MC)
                eat('-') -> left = left.subtract(parseMul(), ENGINE_MC)
                else -> return left
            }
        }
    }

    private fun parseMul(): BigDecimal {
        var left = parsePow()
        while (true) {
            when {
                eat('*') -> left = left.multiply(parsePow(), ENGINE_MC)
                eat('/') -> {
                    val d = parsePow()
                    if (d.compareTo(ZERO) == 0) throw CalcException("Division by zero is not allowed")
                    left = left.divide(d, ENGINE_MC)
                }
                else -> return left
            }
        }
    }

    private fun parsePow(): BigDecimal {
        val base = parseUnary()
        return if (eat('^')) power(base, parsePow()) else base
    }

    private fun parseUnary(): BigDecimal {
        return when {
            eat('-') -> parseUnary().negate()
            eat('+') -> parseUnary()
            else -> parseAtom()
        }
    }

    private fun parseAtom(): BigDecimal {
        skipSpace()
        if (eat('(')) {
            val v = parseCompare()
            if (!eat(')')) fail("Missing ')'")
            return v
        }
        val c = peek() ?: fail("Unexpected end of expression")
        if (c.isDigit() || c == '.') return parseNumber()
        if (c.isLetter() || c == '_') {
            val name = parseIdentifier()
            if (eat('(')) {
                // `if` is special: only the selected branch is evaluated. This keeps
                // unused branches such as `if(rate==0, x/rate, 0)` from dividing by zero.
                if (name.equals("if", ignoreCase = true)) {
                    val condition = parseCompare()
                    if (!eat(',')) fail("Missing ',' after if condition")
                    val thenText = skipBranch(stopAtComma = true)
                    if (!eat(',')) fail("Missing ',' after if branch")
                    val elseText = skipBranch(stopAtComma = false)
                    if (!eat(')')) fail("Missing ')' after if")
                    val selected = if (condition.compareTo(ZERO) != 0) thenText else elseText
                    return Expr(selected).eval(vars)
                }
                val args = mutableListOf<BigDecimal>()
                if (!eat(')')) {
                    do { args.add(parseCompare()) } while (eat(','))
                    if (!eat(')')) fail("Missing ')' after $name")
                }
                return call(name, args)
            }
            return vars[name] ?: fail("Unknown input '$name'")
        }
        fail("Unexpected '$c'")
    }

    /** Advances past one branch of an `if` without evaluating it. */
    private fun skipBranch(stopAtComma: Boolean): String {
        val start = pos
        var depth = 0
        while (pos < source.length) {
            when (source[pos]) {
                '(' -> depth++
                ')' -> {
                    if (depth == 0) break
                    depth--
                }
                ',' -> if (depth == 0 && stopAtComma) return source.substring(start, pos).trim()
            }
            pos++
        }
        return source.substring(start, pos).trim()
    }

    private fun parseNumber(): BigDecimal {
        val start = pos
        while (pos < source.length && (source[pos].isDigit() || source[pos] == '.')) pos++
        if (pos == start) fail("Expected a number")
        return try { BigDecimal(source.substring(start, pos)) } catch (e: NumberFormatException) { fail("Bad number") }
    }

    private fun parseIdentifier(): String {
        val start = pos
        while (pos < source.length && (source[pos].isLetterOrDigit() || source[pos] == '_')) pos++
        return source.substring(start, pos)
    }

    private fun arg(args: List<BigDecimal>, i: Int): BigDecimal =
        args.getOrNull(i) ?: fail("Function needs more arguments")

    private fun call(name: String, a: List<BigDecimal>): BigDecimal = when (name.lowercase()) {
        "abs" -> arg(a, 0).abs()
        "sqrt" -> sqrt(arg(a, 0))
        "min" -> if (a.isEmpty()) ZERO else a.min()
        "max" -> if (a.isEmpty()) ZERO else a.max()
        "sum" -> a.fold(ZERO) { acc, v -> acc.add(v, ENGINE_MC) }
        "avg" -> if (a.isEmpty()) ZERO else a.fold(ZERO) { acc, v -> acc.add(v, ENGINE_MC) }
            .divide(num(a.size), ENGINE_MC)
        "round" -> arg(a, 0).roundTo(arg(a, 1).toInt())
        "floor" -> arg(a, 0).setScale(0, RoundingMode.FLOOR)
        "ceil" -> arg(a, 0).setScale(0, RoundingMode.CEILING)
        "sign" -> num(arg(a, 0).signum())
        "pow" -> power(arg(a, 0), arg(a, 1))
        "pct" -> arg(a, 0).divide(arg(a, 1), ENGINE_MC).multiply(HUNDRED, ENGINE_MC)
        "partpct" -> arg(a, 0).multiply(arg(a, 1), ENGINE_MC).divide(HUNDRED, ENGINE_MC)
        "basefrompct" -> arg(a, 0).divide(ONE.add(arg(a, 1).divide(HUNDRED, ENGINE_MC)), ENGINE_MC)
        "if" -> if (arg(a, 0).compareTo(ZERO) != 0) arg(a, 1) else arg(a, 2)
        "log" -> ln(arg(a, 0).toDouble()).let(::num)
        "ln" -> ln(arg(a, 0).toDouble()).let(::num)
        "exp" -> exp(arg(a, 0).toDouble()).let(::num)
        "gcd" -> Money.gcd(arg(a, 0), arg(a, 1))
        "emi" -> emi(arg(a, 0), arg(a, 1), arg(a, 2))
        "npv" -> npv(arg(a, 0), a.drop(1))
        "irr" -> irr(a)
        "cagr" -> cagr(arg(a, 0), arg(a, 1), arg(a, 2))
        "pmod" -> pmod(arg(a, 0), arg(a, 1))
        "dateadd" -> dateAdd(arg(a, 0), arg(a, 1))
        "tobase" -> toBase(arg(a, 0), arg(a, 1))
        "incometax" -> TaxRules.tax(arg(a, 0), arg(a, 1).toInt(), arg(a, 2).toInt())
        "rebate" -> TaxRules.rebate(arg(a, 0), arg(a, 1), arg(a, 2).toInt(), arg(a, 3).toInt())
        "cess" -> TaxRules.cess(arg(a, 0))
        "surcharge" -> TaxRules.surcharge(arg(a, 0), arg(a, 1))
        else -> fail("Unknown function '$name'")
    }

    companion object {
        private fun sqrt(v: BigDecimal): BigDecimal {
            if (v.signum() < 0) throw CalcException("Square root of a negative number")
            if (v.signum() == 0) return ZERO
            var x = BigDecimal.valueOf(kotlin.math.sqrt(v.toDouble()))
            for (i in 0..24) {
                val next = x.add(v.divide(x, ENGINE_MC), ENGINE_MC).divide(BigDecimal("2"), ENGINE_MC)
                if (next.subtract(x).abs().compareTo(BigDecimal("1E-40")) < 0) return next
                x = next
            }
            return x
        }

        private fun power(base: BigDecimal, exponent: BigDecimal): BigDecimal {
            if (exponent.stripTrailingZeros().scale() <= 0) {
                val n = exponent.toIntExactCompat()
                if (n in -1000..1000) {
                    if (n >= 0) return base.pow(n, ENGINE_MC)
                    return ONE.divide(base.pow(-n, ENGINE_MC), ENGINE_MC)
                }
            }
            if (base.signum() < 0) throw CalcException("Fractional power of a negative number")
            if (base.signum() == 0) return ZERO
            val d = exp(exponent.toDouble() * ln(base.toDouble()))
            return if (d.isNaN() || d.isInfinite()) throw CalcException("Power is out of range") else num(d)
        }

        private fun BigDecimal.toIntExactCompat(): Int {
            val d = this.toBigInteger().toInt()
            if (num(d).compareTo(this) != 0) throw CalcException("Exponent must be a whole number")
            return d
        }

        /** Equated monthly instalment. Rate is the annual nominal rate in percent, n is months. */
        fun emi(principal: BigDecimal, annualRatePercent: BigDecimal, months: BigDecimal): BigDecimal {
            if (principal.signum() <= 0) throw CalcException("Loan amount must be positive")
            if (months.compareTo(ZERO) <= 0) throw CalcException("Tenure must be positive")
            val r = annualRatePercent.divide(HUNDRED.multiply(BigDecimal("12")), ENGINE_MC)
            if (r.compareTo(ZERO) == 0) return principal.divide(months, ENGINE_MC)
            val onePlusR = ONE.add(r)
            val factor = onePlusR.pow(months.toInt())
            return principal.multiply(r, ENGINE_MC).multiply(factor, ENGINE_MC)
                .divide(factor.subtract(ONE), ENGINE_MC)
        }

        fun npv(ratePercent: BigDecimal, flows: List<BigDecimal>): BigDecimal {
            if (flows.isEmpty()) return ZERO
            val r = ratePercent.divide(HUNDRED, ENGINE_MC)
            var total = ZERO
            flows.forEachIndexed { i, cf ->
                total = total.add(cf.divide(ONE.add(r).pow(i, ENGINE_MC), ENGINE_MC), ENGINE_MC)
            }
            return total
        }

        /** Newton-Raphson IRR for a conventional cash-flow series (sign change required). */
        fun irr(flows: List<BigDecimal>): BigDecimal {
            if (flows.size < 2) throw CalcException("IRR needs at least two cash flows")
            if (flows.first().signum() >= 0) throw CalcException("First cash flow must be an outflow")
            var rate = BigDecimal("0.1")
            for (i in 0..199) {
                var npvValue = ZERO
                flows.forEachIndexed { t, cf ->
                    npvValue = npvValue.add(cf.divide(ONE.add(rate).pow(t, ENGINE_MC), ENGINE_MC), ENGINE_MC)
                }
                var deriv = ZERO
                flows.forEachIndexed { t, cf ->
                    if (t > 0) deriv = deriv.subtract(
                        BigDecimal(t).multiply(cf).divide(ONE.add(rate).pow(t + 1, ENGINE_MC), ENGINE_MC), ENGINE_MC)
                }
                if (deriv.abs().compareTo(BigDecimal("1E-20")) < 0) break
                val next = rate.subtract(npvValue.divide(deriv, ENGINE_MC))
                if (next <= ONE.negate()) break
                if (next.subtract(rate).abs() < BigDecimal("1E-12")) return next.multiply(HUNDRED, ENGINE_MC).strip()
                rate = next
            }
            throw CalcException("IRR could not be converged for these cash flows")
        }

        fun cagr(begin: BigDecimal, end: BigDecimal, years: BigDecimal): BigDecimal {
            if (begin.compareTo(ZERO) <= 0 || years.compareTo(ZERO) <= 0) throw CalcException("Beginning value and years must be positive")
            return ((end.toDouble() / begin.toDouble()).pow(1.0 / years.toDouble()) - 1.0).let(::num).multiply(HUNDRED, ENGINE_MC)
        }

        /** Present value of a single future amount. */
        fun pmod(future: BigDecimal, ratePercent: BigDecimal): BigDecimal =
            future.divide(ONE.add(ratePercent.divide(HUNDRED, ENGINE_MC)), ENGINE_MC)

        fun dateAdd(date: BigDecimal, days: BigDecimal): BigDecimal {
            val s = date.toBigInteger().toString().padStart(8, '0')
            if (s.length != 8) throw CalcException("Enter a date as YYYY-MM-DD")
            return try {
                val d = java.time.LocalDate.of(s.substring(0, 4).toInt(), s.substring(4, 6).toInt(), s.substring(6, 8).toInt())
                    .plusDays(days.toLong())
                BigDecimal(d.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd")))
            } catch (e: Exception) { throw CalcException("Invalid date") }
        }

        /** Returns the base-b digits as a decimal number (bases 2, 8 and 10). */
        fun toBase(value: BigDecimal, base: BigDecimal): BigDecimal {
            val b = base.toInt()
            if (b !in listOf(2, 8, 10)) throw CalcException("Choose binary, octal or decimal")
            var v = value.toBigInteger().abs()
            if (v == java.math.BigInteger.ZERO) return ZERO
            val digits = mutableListOf<Int>()
            while (v > java.math.BigInteger.ZERO) {
                digits.add(v.mod(java.math.BigInteger.valueOf(b.toLong())).toInt())
                v = v.divide(java.math.BigInteger.valueOf(b.toLong()))
            }
            val text = digits.reversed().joinToString("")
            return BigDecimal(text)
        }
    }
}

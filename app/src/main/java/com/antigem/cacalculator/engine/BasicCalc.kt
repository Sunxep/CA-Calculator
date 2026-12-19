package com.antigem.cacalculator.engine

import java.math.BigDecimal
import java.math.MathContext
import java.math.RoundingMode

/**
 * Safe evaluator for the standard Calculator tab. Independent from the CA calculator engine.
 * Supports + - * / % parentheses, decimals, unary minus/plus, and repeated-equals via [repeat].
 */
object BasicCalc {
    private val MC = MathContext(20, RoundingMode.HALF_UP)

    data class EvalResult(val value: BigDecimal? = null, val error: String? = null, val normalized: String = "")

    fun evaluate(expr: String): EvalResult {
        val src = normalize(expr)
        if (src.isBlank()) return EvalResult(error = "Enter an expression")
        return try {
            val p = Parser(src)
            val v = p.parseExpr()
            p.skipSpaces()
            if (!p.end()) return EvalResult(error = "Invalid expression")
            if (v == null) EvalResult(error = "Invalid expression") else EvalResult(value = v.stripTrailingZeros().let { if (it.compareTo(BigDecimal.ZERO) == 0) BigDecimal.ZERO else it }, normalized = src)
        } catch (e: CalcException) {
            EvalResult(error = e.message ?: "Invalid expression")
        } catch (_: Exception) {
            EvalResult(error = "Invalid expression")
        }
    }

    fun format(value: BigDecimal, maxDecimals: Int = 12): String {
        val s = value.setScale(maxDecimals, RoundingMode.HALF_UP).stripTrailingZeros().toPlainString()
        return if (s == "-0") "0" else s
    }

    /** Apply percent in a calculator-friendly way: "50+10%" -> "50+(50*10/100)". */
    fun applyPercent(expression: String): String {
        val src = normalize(expression)
        if (src.isEmpty()) return src
        // find trailing number
        var i = src.length - 1
        while (i >= 0 && (src[i].isDigit() || src[i] == '.')) i--
        val numStr = src.substring(i + 1)
        if (numStr.isEmpty() || numStr == ".") return src
        val num = try { BigDecimal(numStr) } catch (_: Exception) { return src }
        val before = src.substring(0, i + 1)
        // if preceded by + or - apply relative percent, else just divide by 100
        val j = before.length - 1
        return when {
            j >= 0 && (before[j] == '+' || before[j] == '-') -> {
                val baseStr = before.dropLast(1)
                val base = evaluateSimple(baseStr) ?: return before + (num.divide(BigDecimal(100), MC)).stripTrailingZeros().toPlainString()
                val pct = base.multiply(num, MC).divide(BigDecimal(100), MC)
                baseStr + before[j] + pct.stripTrailingZeros().toPlainString()
            }
            else -> before + num.divide(BigDecimal(100), MC).stripTrailingZeros().toPlainString()
        }
    }

    private fun evaluateSimple(expr: String): BigDecimal? = evaluate(expr).value

    private fun normalize(s: String): String = s.trim()
        .replace('×', '*')
        .replace('÷', '/')
        .replace('−', '-')
        .replace(" ", "")

    private class Parser(private val s: String) {
        var i = 0
        fun end() = i >= s.length
        fun skipSpaces() { while (i < s.length && s[i].isWhitespace()) i++ }
        private fun peek(): Char? { skipSpaces(); return s.getOrNull(i) }
        private fun eat(c: Char): Boolean { if (peek() == c) { i++; return true }; return false }

        fun parseExpr(): BigDecimal = parseAdd()

        private fun parseAdd(): BigDecimal {
            var v = parseMul()
            while (true) {
                skipSpaces()
                when (s.getOrNull(i)) {
                    '+' -> { i++; v = v.add(parseMul(), MC) }
                    '-' -> { i++; v = v.subtract(parseMul(), MC) }
                    else -> return v
                }
            }
        }

        private fun parseMul(): BigDecimal {
            var v = parseUnary()
            while (true) {
                skipSpaces()
                when (s.getOrNull(i)) {
                    '*' -> { i++; v = v.multiply(parseUnary(), MC) }
                    '/' -> {
                        i++; val d = parseUnary()
                        if (d.compareTo(BigDecimal.ZERO) == 0) throw CalcException("Can't divide by 0")
                        v = v.divide(d, 12, RoundingMode.HALF_UP)
                    }
                    '%' -> {
                        // postfix percent: treat as /100
                        i++; v = v.divide(BigDecimal(100), MC)
                    }
                    else -> return v
                }
            }
        }

        private fun parseUnary(): BigDecimal {
            skipSpaces()
            return when (s.getOrNull(i)) {
                '+' -> { i++; parseUnary() }
                '-' -> { i++; parseUnary().negate() }
                else -> parseAtom()
            }
        }

        private fun parseAtom(): BigDecimal {
            skipSpaces()
            if (eat('(')) {
                val v = parseExpr()
                if (!eat(')')) throw CalcException("Missing ')'")
                return v
            }
            return parseNumber()
        }

        private fun parseNumber(): BigDecimal {
            skipSpaces()
            val start = i
            var dot = false
            while (i < s.length && (s[i].isDigit() || (s[i] == '.' && !dot))) {
                if (s[i] == '.') dot = true
                i++
            }
            if (start == i) throw CalcException("Invalid expression")
            val raw = s.substring(start, i)
            if (raw == ".") throw CalcException("Invalid expression")
            return try { BigDecimal(raw) } catch (_: Exception) { throw CalcException("Invalid number") }
        }
    }
}

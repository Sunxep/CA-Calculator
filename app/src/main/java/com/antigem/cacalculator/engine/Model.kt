package com.antigem.cacalculator.engine

import java.math.BigDecimal

enum class FieldType { NUMBER, SELECT, TEXT, DATE }
enum class OutputKind { MONEY, NUMBER, PERCENT, RATIO, TEXT, DATE }

data class InputField(
    val key: String,
    val label: String,
    val unit: String = "",
    val default: String = "0",
    val type: FieldType = FieldType.NUMBER,
    val options: List<String> = emptyList(),
    val help: String = ""
)

data class Output(
    val label: String,
    val expr: String,
    val unit: String = "",
    val kind: OutputKind = OutputKind.MONEY
)

data class CalcDef(
    val id: String,
    val name: String,
    val category: String,
    val description: String,
    val subcategory: String = "",
    val tags: String = "",
    val fields: List<InputField> = emptyList(),
    val outputs: List<Output> = emptyList(),
    val formula: String = "",
    val steps: List<String> = emptyList(),
    val note: String = "",
    val comingSoon: Boolean = false,
    val home: Boolean = false
) {
    val searchText: String by lazy {
        listOf(name, category, subcategory, description, tags, id.replace('_', ' '))
            .joinToString(" ").lowercase()
    }
}

data class ResultLine(val label: String, val display: String, val kind: OutputKind)

data class CalcResult(
    val lines: List<ResultLine> = emptyList(),
    val steps: List<String> = emptyList(),
    val error: String? = null,
    val values: Map<String, String> = emptyMap()
)

data class FormatCfg(val precision: Int = 2, val indian: Boolean = true, val currency: String = "INR")

object CalculatorEngine {
    fun evaluate(def: CalcDef, raw: Map<String, String>, cfg: FormatCfg): CalcResult {
        if (def.comingSoon) return CalcResult(error = "This calculator is not implemented yet.")
        return try {
            val vars = mutableMapOf<String, BigDecimal>()
            def.fields.forEach { f ->
                val s = raw[f.key] ?: ""
                when (f.type) {
                    FieldType.NUMBER -> vars[f.key] = bd(s)
                    FieldType.SELECT -> {
                        val v = s.ifBlank { f.default }
                        vars[f.key] = try { bd(v) } catch (_: CalcException) { ZERO }
                    }
                    FieldType.TEXT, FieldType.DATE -> {
                        if (s.isBlank()) throw CalcException("Enter ${f.label}")
                        vars[f.key] = try { bd(s) } catch (_: CalcException) { ZERO }
                    }
                }
            }
            val lines = def.outputs.map { out ->
                val v = Expr(out.expr).eval(vars)
                val display = when (out.kind) {
                    OutputKind.MONEY -> Money.money(v, cfg.currency, cfg.precision, cfg.indian)
                    OutputKind.PERCENT -> Money.percent(v, cfg.precision)
                    OutputKind.NUMBER -> Money.format(v, cfg.precision, cfg.indian)
                    OutputKind.RATIO -> if (v.abs().compareTo(HUNDRED) < 0) Money.format(v, 4, false) + " : 1" else Money.format(v, 2, false) + " : 1"
                    OutputKind.TEXT -> v.strip().toPlainString()
                    OutputKind.DATE -> Money.formatDate(v)
                }
                ResultLine(out.label, display, out.kind)
            }
            CalcResult(lines = lines, steps = buildSteps(def, vars, cfg), values = raw)
        } catch (e: CalcException) {
            CalcResult(error = e.message ?: "Invalid input")
        } catch (e: ArithmeticException) {
            CalcResult(error = "Calculation overflowed — check the input values")
        } catch (e: Exception) {
            CalcResult(error = "Could not calculate: ${e.message ?: "invalid input"}")
        }
    }

    private fun buildSteps(def: CalcDef, vars: Map<String, BigDecimal>, cfg: FormatCfg): List<String> {
        val out = mutableListOf<String>()
        if (def.formula.isNotBlank()) out.add("Formula: ${def.formula}")
        if (def.steps.isEmpty()) {
            val inputs = def.fields.filterNot { it.type == FieldType.SELECT }.joinToString(" · ") { f ->
                "${f.label} = ${Money.format(vars[f.key] ?: ZERO, cfg.precision, cfg.indian)}${f.unit}"
            }
            if (inputs.isNotBlank()) out.add("Given: $inputs")
            def.outputs.forEach { o ->
                val v = try { Expr(o.expr).eval(vars) } catch (_: Exception) { null }
                out.add("${o.label} = ${formatByKind(v, o.kind, cfg)}")
            }
        } else {
            def.steps.forEach { template -> out.add(expand(template, def, vars, cfg)) }
        }
        if (def.note.isNotBlank()) out.add("Note: ${def.note}")
        out.add("Policy: working uses full precision; results shown to ${cfg.precision} decimals.")
        return out
    }

    private fun formatByKind(v: BigDecimal?, kind: OutputKind, cfg: FormatCfg): String = when (kind) {
        OutputKind.MONEY -> Money.money(v, cfg.currency, cfg.precision, cfg.indian)
        OutputKind.PERCENT -> Money.percent(v, cfg.precision)
        OutputKind.NUMBER -> Money.format(v, cfg.precision, cfg.indian)
        OutputKind.RATIO -> Money.format(v, 4, false) + " : 1"
        OutputKind.TEXT -> v?.strip()?.toPlainString() ?: "—"
        OutputKind.DATE -> Money.formatDate(v)
    }

    /** Template markers: {{key}} input, {{n:expr}} computed number, {{m:expr}} money, {{p:expr}} percent, {{r:key}} raw. */
    private fun expand(template: String, def: CalcDef, vars: Map<String, BigDecimal>, cfg: FormatCfg): String {
        var s = template
        val regex = Regex("\\{\\{([^}]+)\\}\\}")
        return regex.replace(s) { m ->
            val token = m.groupValues[1]
            when {
                token.startsWith("m:") -> Money.money(evalSafe(token.drop(2), vars), cfg.currency, cfg.precision, cfg.indian)
                token.startsWith("p:") -> Money.percent(evalSafe(token.drop(2), vars), cfg.precision)
                token.startsWith("r:") -> (vars[token.drop(2)] ?: ZERO).strip().toPlainString()
                token.startsWith("n:") -> Money.format(evalSafe(token.drop(2), vars), cfg.precision, cfg.indian)
                vars.containsKey(token) -> Money.format(vars[token] ?: ZERO, cfg.precision, cfg.indian)
                else -> m.value
            }
        }
    }

    private fun evalSafe(expr: String, vars: Map<String, BigDecimal>): BigDecimal? =
        try { Expr(expr).eval(vars) } catch (_: Exception) { null }
}

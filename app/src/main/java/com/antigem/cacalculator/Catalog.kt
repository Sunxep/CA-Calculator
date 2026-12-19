package com.antigem.cacalculator

import com.antigem.cacalculator.engine.CalcDef
import com.antigem.cacalculator.engine.advancedCalculators
import com.antigem.cacalculator.engine.coreCalculators
import com.antigem.cacalculator.engine.financeCalculators
import com.antigem.cacalculator.engine.taxCalculators

object Catalog {
    val all: List<CalcDef> = (coreCalculators + financeCalculators + taxCalculators + advancedCalculators)
        .distinctBy { it.id }
        .sortedBy { it.name }

    val byId: Map<String, CalcDef> = all.associateBy { it.id }

    val categories: List<String> = all.map { it.category }.distinct().sorted()

    /** Home is deliberately limited to the everyday basics, not the whole library. */
    val basicIds: List<String> = listOf(
        "addition", "subtraction", "percentage", "average", "ratio",
        "profit_loss", "discount", "simple_interest", "compound_interest", "emi",
        "gst_calculation", "gst_inclusive", "tax_liability", "net_sales", "gross_profit",
        "cost_of_goods_sold", "working_capital", "current_ratio", "return_on_investment",
        "bep_units", "npv", "cagr", "straight_line", "wdv", "interest_on_capital"
    )

    fun home(order: List<String>): List<CalcDef> {
        val canonical = basicIds
        val merged = (order.filter { it in canonical } + canonical).distinct()
        return merged.mapNotNull { byId[it] }
    }

    fun search(query: String, category: String = "All"): List<CalcDef> {
        val tokens = query.trim().lowercase()
            .replace(Regex("[^a-z0-9\\s]"), " ")
            .split(Regex("\\s+"))
            .filter { it.isNotBlank() }
        return all.filter { def ->
            (category == "All" || def.category == category) &&
                tokens.all { token -> def.searchText.contains(token) }
        }.sortedWith(
            compareByDescending<CalcDef> { it.name.startsWith(query.trim(), ignoreCase = true) }
                .thenBy { it.name }
        )
    }

    fun forCategory(category: String): List<CalcDef> =
        all.filter { category == "All" || it.category == category }

    fun categoryCounts(): Map<String, Int> = all.groupingBy { it.category }.eachCount()
}

package com.antigem.cacalculator.engine

import java.math.BigDecimal

/**
 * Versioned, centralised Indian income-tax rule sets. No rate is embedded in a
 * calculator definition: every income-tax calculator calls this engine with the
 * selected financial year and regime, and the UI shows which set was used.
 * Rates are for education/practice use — always verify against the Finance Act.
 */
object TaxRules {
    data class Slab(val upTo: BigDecimal, val rate: BigDecimal)
    data class RuleSet(
        val fy: String,
        val regime: String,
        val slabs: List<Slab>,
        val rebateIncomeLimit: BigDecimal,
        val rebateTaxCap: BigDecimal? = null,
        val source: String
    )

    private fun b(v: String) = BigDecimal(v)

    val sets: List<RuleSet> = listOf(
        RuleSet(
            fy = "FY 2024-25 (AY 2025-26)", regime = "New (default)",
            slabs = listOf(
                Slab(b("300000"), ZERO), Slab(b("600000"), b("5")),
                Slab(b("900000"), b("10")), Slab(b("1200000"), b("15")),
                Slab(b("1500000"), b("20")), Slab(b("3000000"), b("25")),
                Slab(b("999999999999"), b("30"))
            ),
            rebateIncomeLimit = b("700000"),
            source = "Finance Act 2024, new tax regime"
        ),
        RuleSet(
            fy = "FY 2025-26 (AY 2026-27)", regime = "New (default)",
            slabs = listOf(
                Slab(b("400000"), ZERO), Slab(b("800000"), b("5")),
                Slab(b("1200000"), b("10")), Slab(b("1600000"), b("15")),
                Slab(b("2000000"), b("20")), Slab(b("2400000"), b("25")),
                Slab(b("999999999999"), b("30"))
            ),
            rebateIncomeLimit = b("1200000"),
            source = "Finance Act 2025, new tax regime"
        ),
        RuleSet(
            fy = "FY 2024-25 (AY 2025-26)", regime = "Old (with deductions)",
            slabs = listOf(
                Slab(b("250000"), ZERO), Slab(b("500000"), b("5")),
                Slab(b("1000000"), b("20")), Slab(b("999999999999"), b("30"))
            ),
            rebateIncomeLimit = b("500000"), rebateTaxCap = b("12500"),
            source = "Old regime slabs, FY 2024-25"
        ),
        RuleSet(
            fy = "FY 2025-26 (AY 2026-27)", regime = "Old (with deductions)",
            slabs = listOf(
                Slab(b("250000"), ZERO), Slab(b("500000"), b("5")),
                Slab(b("1000000"), b("20")), Slab(b("999999999999"), b("30"))
            ),
            rebateIncomeLimit = b("500000"), rebateTaxCap = b("12500"),
            source = "Old regime slabs, FY 2025-26"
        )
    )

    fun rule(fyCode: Int, regimeCode: Int): RuleSet {
        val fy = if (fyCode == 1) "FY 2024-25 (AY 2025-26)" else "FY 2025-26 (AY 2026-27)"
        val regime = if (regimeCode == 1) "New (default)" else "Old (with deductions)"
        return sets.first { it.fy == fy && it.regime == regime }
    }

    fun tax(taxable: BigDecimal, fyCode: Int, regimeCode: Int): BigDecimal {
        if (taxable.signum() <= 0) return ZERO
        var lower = ZERO
        var tax = ZERO
        for (slab in rule(fyCode, regimeCode).slabs) {
            if (taxable > lower) {
                val upper = minOf(slab.upTo, taxable)
                tax = tax.add(upper.subtract(lower).multiply(slab.rate, ENGINE_MC).divide(HUNDRED, ENGINE_MC), ENGINE_MC)
                lower = slab.upTo
            } else break
        }
        return tax.setScale(0, java.math.RoundingMode.HALF_UP)
    }

    fun rebate(tax: BigDecimal, taxable: BigDecimal, fyCode: Int, regimeCode: Int): BigDecimal {
        val r = rule(fyCode, regimeCode)
        if (taxable > r.rebateIncomeLimit) return ZERO
        val cap = r.rebateTaxCap
        return if (cap == null) tax else minOf(tax, cap)
    }

    fun surchargeRate(taxable: BigDecimal): BigDecimal = when {
        taxable > b("50000000") -> b("30")
        taxable > b("20000000") -> b("25")
        taxable > b("10000000") -> b("15")
        taxable > b("5000000") -> b("10")
        else -> ZERO
    }

    fun surcharge(tax: BigDecimal, taxable: BigDecimal): BigDecimal =
        tax.multiply(surchargeRate(taxable), ENGINE_MC).divide(HUNDRED, ENGINE_MC)
            .setScale(0, java.math.RoundingMode.HALF_UP)

    fun cess(taxAndSurcharge: BigDecimal): BigDecimal =
        taxAndSurcharge.multiply(b("4"), ENGINE_MC).divide(HUNDRED, ENGINE_MC)
            .setScale(0, java.math.RoundingMode.HALF_UP)

    /** GST is split equally between CGST and SGST for intra-state, and levied as IGST for inter-state. */
    fun gst(taxable: BigDecimal, rate: BigDecimal, interState: Boolean): Triple<BigDecimal, BigDecimal, BigDecimal> {
        val total = taxable.multiply(rate, ENGINE_MC).divide(HUNDRED, ENGINE_MC)
        return if (interState) Triple(ZERO, ZERO, total) else {
            val half = total.divide(b("2"), ENGINE_MC)
            Triple(half, half, ZERO)
        }
    }
}

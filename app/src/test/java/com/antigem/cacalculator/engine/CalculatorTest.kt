package com.antigem.cacalculator.engine

import com.antigem.cacalculator.Catalog
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test

class CalculatorTest {
    private val cfg = FormatCfg()

    private fun evaluate(id: String, values: Map<String, String> = emptyMap()): CalcResult {
        val def = Catalog.byId[id] ?: error("Missing calculator: $id")
        val raw = def.fields.associate { it.key to it.default } + values
        return CalculatorEngine.evaluate(def, raw, cfg)
    }

    private fun shown(id: String, label: String, values: Map<String, String> = emptyMap()): String {
        val result = evaluate(id, values)
        assertNotNull("Error: ${result.error}", result.lines.firstOrNull { it.label == label }?.display)
        return result.lines.first { it.label == label }.display
    }

    @Test
    fun `every calculator evaluates with its default inputs`() {
        val failures = Catalog.all.mapNotNull { def ->
            val raw = def.fields.associate { it.key to it.default }
            val error = CalculatorEngine.evaluate(def, raw, cfg).error
            if (error == null) null else "${def.id}: $error"
        }
        assertTrue(failures.joinToString("\n"), failures.isEmpty())
    }

    @Test
    fun `search understands abbreviations and aliases`() {
        val cases = mapOf(
            "BEP" to "bep_units",
            "WDV" to "wdv",
            "ROI" to "return_on_investment",
            "GST inclusive" to "gst_inclusive"
        )
        cases.forEach { (query, expected) ->
            assertTrue("$query did not find $expected",
                Catalog.search(query).any { it.id == expected })
        }
    }

    @Test
    fun `percentage and profit formulas`() {
        assertEquals("₹180.00", shown("percentage", "Percentage amount"))
        assertEquals("₹250.00", shown("profit_loss", "Profit"))
        assertEquals("25.00%", shown("profit_loss", "Profit %"))
    }

    @Test
    fun `interest and EMI formulas`() {
        assertEquals("₹30,000.00", shown("simple_interest", "Interest"))
        assertEquals("₹1,30,000.00", shown("simple_interest", "Amount"))
        assertEquals("₹1,33,100.00", shown("compound_interest", "Amount",
            mapOf("freq" to "1")))
        assertEquals("₹10,623.52", shown("emi", "EMI"))
    }

    @Test
    fun `GST splits and inclusive reverse calculation`() {
        assertEquals("₹900.00", shown("gst_calculation", "CGST"))
        assertEquals("₹900.00", shown("gst_calculation", "SGST"))
        assertEquals("₹0.00", shown("gst_calculation", "IGST"))
        assertEquals("₹1,800.00", shown("gst_calculation", "Total GST"))
        assertEquals("₹11,800.00", shown("gst_calculation", "Invoice total"))
        assertEquals("₹10,000.00", shown("gst_inclusive", "Taxable value"))
        assertEquals("₹1,800.00", shown("gst_inclusive", "GST amount"))
        assertEquals("₹1,800.00", shown("gst_calculation", "IGST",
            mapOf("scope" to "2")))
    }

    @Test
    fun `tax liability uses the versioned rule set`() {
        assertEquals("₹0.00", shown("tax_liability", "Total tax liability"))
        assertEquals("₹78,000.00", shown("tax_liability", "Total tax liability",
            mapOf("taxable" to "1300000", "fy" to "2", "regime" to "1")))
    }

    @Test
    fun `management and depreciation formulas`() {
        assertEquals("20.00%", shown("return_on_investment", "ROI"))
        assertEquals("7,500.00", shown("bep_units", "BEP (units)"))
        assertEquals("₹90,000.00", shown("straight_line", "Annual depreciation"))
        assertEquals("₹64,000.00", shown("wdv", "Depreciation this year"))
        assertEquals("₹2,56,000.00", shown("wdv", "Closing WDV"))
    }

    @Test
    fun `financial analysis formulas`() {
        assertEquals("₹19,260.98", shown("npv", "NPV"))
        val irr = Expr.irr(listOf(
            java.math.BigDecimal("-500000"), java.math.BigDecimal("150000"),
            java.math.BigDecimal("160000"), java.math.BigDecimal("170000"),
            java.math.BigDecimal("180000")
        ))
        assertTrue("IRR was $irr", irr.toDouble() in 8.0..12.0)
    }

    @Test
    fun `working notes are generated`() {
        val result = evaluate("simple_interest")
        assertTrue(result.steps.any { it.contains("SI") || it.contains("Interest") })
        assertTrue(result.steps.any { it.contains("full precision") })
    }

    @Test
    fun `empty required inputs produce an error not a fake result`() {
        val def = Catalog.byId["simple_interest"] ?: error("missing")
        val empty = def.fields.associate { it.key to "" }
        val result = CalculatorEngine.evaluate(def, empty, cfg)
        assertTrue("Expected an error for empty inputs", result.error != null)
    }

    @Test
    fun `standard calculator evaluates expressions safely`() {
        assertEquals("5", BasicCalc.format(BasicCalc.evaluate("2+3").value!!))
        assertEquals("6", BasicCalc.format(BasicCalc.evaluate("2*3").value!!))
        assertEquals("2.5", BasicCalc.format(BasicCalc.evaluate("5/2").value!!))
        assertEquals("14", BasicCalc.format(BasicCalc.evaluate("2+3*4").value!!))
        assertEquals("20", BasicCalc.format(BasicCalc.evaluate("(2+3)*4").value!!))
        assertEquals("0.5", BasicCalc.format(BasicCalc.evaluate("50%").value!!))
        assertEquals("-5", BasicCalc.format(BasicCalc.evaluate("-2-3").value!!))
        assertTrue(BasicCalc.evaluate("5/0").error != null)
        assertTrue(BasicCalc.evaluate("2+").error != null)
    }
}

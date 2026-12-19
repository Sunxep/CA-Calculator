package com.antigem.cacalculator.ui

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Backspace
import androidx.compose.material.icons.filled.ContentCopy
import androidx.compose.material.icons.filled.History
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalClipboardManager
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.antigem.cacalculator.AppModel
import com.antigem.cacalculator.engine.BasicCalc
import java.math.BigDecimal

@Composable
fun StandardCalculatorScreen(model: AppModel, modifier: Modifier = Modifier) {
    val clipboard = LocalClipboardManager.current
    var showHistory by remember { mutableStateOf(false) }
    var lastOp by remember { mutableStateOf<String?>(null) }
    var lastOperand by remember { mutableStateOf<String?>(null) }
    var justEvaluated by remember { mutableStateOf(false) }

    fun currentExpr() = model.calcExpression
    fun setExpr(v: String) { model.calcExpression = v }
    fun setResult(v: String) { model.calcResult = v }

    fun appendDigit(d: String) {
        val expr = currentExpr()
        if (justEvaluated) {
            // start fresh after equals when typing a number
            setExpr(d)
            setResult("")
            justEvaluated = false
            lastOp = null; lastOperand = null
            return
        }
        setExpr(expr + d)
    }

    fun appendDot() {
        val expr = currentExpr()
        if (justEvaluated) {
            setExpr("0.")
            setResult("")
            justEvaluated = false
            lastOp = null; lastOperand = null
            return
        }
        // prevent multiple dots in current number segment
        val seg = currentNumberSegment(expr)
        if ('.' in seg) return
        setExpr(if (expr.isEmpty() || expr.last() in "(+-×÷*/") expr + "0." else expr + ".")
    }

    fun appendOperator(op: String) {
        val expr = currentExpr()
        if (expr.isEmpty()) {
            if (op == "-") setExpr("-")
            return
        }
        if (justEvaluated) {
            // continue from result
            val base = model.calcResult.ifBlank { expr }
            setExpr(base + op)
            justEvaluated = false
            lastOp = null; lastOperand = null
            return
        }
        val last = expr.last()
        setExpr(when {
            last in "+-×÷*/" -> expr.dropLast(1) + op
            last == '(' && op != "-" -> expr // don't put binary op right after (
            else -> expr + op
        })
    }

    fun appendParen() {
        val expr = currentExpr()
        val opens = expr.count { it == '(' }
        val closes = expr.count { it == ')' }
        val last = expr.lastOrNull()
        val shouldClose = opens > closes && (last != null && (last.isDigit() || last == ')' || last == '.'))
        setExpr(if (shouldClose) expr + ")" else {
            if (justEvaluated) { justEvaluated = false; lastOp = null; lastOperand = null; "(" }
            else if (last == null || last in "+-×÷*/(") expr + "(" else expr + "×("
        })
    }

    fun clearAll() {
        setExpr(""); setResult(""); lastOp = null; lastOperand = null; justEvaluated = false
    }

    fun backspace() {
        val expr = currentExpr()
        if (expr.isNotEmpty()) {
            setExpr(expr.dropLast(1))
            justEvaluated = false
        }
    }

    fun toggleSign() {
        val expr = currentExpr()
        if (expr.isEmpty()) { setExpr("-"); return }
        if (justEvaluated) {
            val r = model.calcResult
            if (r.isNotBlank() && r.toBigDecimalOrNull() != null) {
                val toggled = if (r.startsWith("-")) r.drop(1) else "-$r"
                setExpr(toggled); setResult(""); justEvaluated = false
                lastOp = null; lastOperand = null
            }
            return
        }
        val (prefix, seg) = splitCurrentNumber(expr)
        if (seg.isEmpty()) {
            if (expr.endsWith("(") || expr.isEmpty()) setExpr(expr + "-")
            return
        }
        if (seg.startsWith("-")) {
            setExpr(prefix + seg.drop(1))
        } else {
            setExpr(prefix + "-" + seg)
        }
    }

    fun applyPercent() {
        val expr = currentExpr()
        if (expr.isEmpty()) return
        val result = BasicCalc.applyPercent(expr)
        setExpr(result)
        justEvaluated = false
    }

    fun doEquals() {
        val expr = currentExpr()
        if (expr.isBlank()) return
        // repeated equals: if just evaluated, re-apply last op+operand
        val evalExpr = if (justEvaluated && lastOp != null && lastOperand != null) {
            val base = model.calcResult.ifBlank { expr }
            base + lastOp + lastOperand
        } else {
            // capture last operator and operand for repeated equals
            captureLastOp(expr)?.let { (op, operand) -> lastOp = op; lastOperand = operand }
            expr
        }
        val res = BasicCalc.evaluate(evalExpr)
        if (res.error != null) {
            setResult(res.error)
        } else {
            val value = res.value ?: BigDecimal.ZERO
            val formatted = BasicCalc.format(value)
            setResult(formatted)
            // store history
            val line = evalExpr to formatted
            model.calcHistory = (listOf(line) + model.calcHistory).take(50)
            setExpr(evalExpr)
            justEvaluated = true
        }
    }

    fun memoryClear() { model.calcMemory = 0.0; model.calcHasMemory = false }
    fun memoryRecall() {
        val v = BigDecimal(model.calcMemory).stripTrailingZeros().toPlainString()
        if (justEvaluated) { setExpr(v); setResult(""); justEvaluated = false; lastOp = null; lastOperand = null }
        else {
            val expr = currentExpr()
            val last = expr.lastOrNull()
            setExpr(if (last == null || last in "+-×÷*/(") expr + v else expr + "×" + v)
        }
    }
    fun memoryAdd() {
        val v = currentValue(model) ?: return
        model.calcMemory = model.calcMemory + v.toDouble()
        model.calcHasMemory = true
    }
    fun memorySubtract() {
        val v = currentValue(model) ?: return
        model.calcMemory = model.calcMemory - v.toDouble()
        model.calcHasMemory = true
    }

    Column(
        modifier = modifier.fillMaxSize().padding(horizontal = 20.dp).padding(top = 20.dp, bottom = 120.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text("Calculator", style = MaterialTheme.typography.displayLarge, color = CA.Text)
                Spacer(Modifier.height(4.dp))
                Text("Standard calculator, quick and precise.", style = MaterialTheme.typography.bodyMedium, color = CA.Muted)
            }
            Box(
                Modifier.size(40.dp).clip(RoundedCornerShape(12.dp)).background(CA.Glass)
                    .border(1.dp, CA.Border, RoundedCornerShape(12.dp))
                    .clickable { showHistory = !showHistory },
                contentAlignment = Alignment.Center
            ) {
                Icon(Icons.Default.History, contentDescription = "History", tint = if (showHistory) CA.Accent else CA.Muted, modifier = Modifier.size(20.dp))
            }
        }

        Spacer(Modifier.height(12.dp))

        // Display
        GlassBox(strong = true) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                if (model.calcHasMemory) {
                    Text("M", style = MaterialTheme.typography.labelMedium, color = CA.Accent)
                }
                Spacer(Modifier.weight(1f))
                if (model.calcResult.isNotBlank() && !model.calcResult.startsWith("Can") && !model.calcResult.startsWith("Inv") && !model.calcResult.startsWith("Mis")) {
                    Icon(Icons.Default.ContentCopy, contentDescription = "Copy result", tint = CA.Muted,
                        modifier = Modifier.size(18.dp).clickable {
                            clipboard.setText(AnnotatedString(model.calcResult))
                        })
                }
            }
            Spacer(Modifier.height(8.dp))
            Text(
                text = model.calcExpression.ifBlank { " " },
                style = MaterialTheme.typography.bodyLarge,
                color = CA.Muted,
                modifier = Modifier.fillMaxWidth(),
                textAlign = TextAlign.End,
                maxLines = 2,
                overflow = TextOverflow.StartEllipsis
            )
            Spacer(Modifier.height(8.dp))
            AnimatedContent(
                targetState = model.calcResult.ifBlank { if (model.calcExpression.isBlank()) "0" else "" },
                transitionSpec = { fadeIn() togetherWith fadeOut() },
                label = "result"
            ) { value ->
                Text(
                    text = value.ifBlank { " " },
                    style = MaterialTheme.typography.displayLarge.copy(fontSize = 40.sp, fontWeight = FontWeight.SemiBold),
                    color = if (value.startsWith("Can") || value.startsWith("Inv") || value.startsWith("Mis")) CA.Danger else CA.Text,
                    modifier = Modifier.fillMaxWidth(),
                    textAlign = TextAlign.End,
                    maxLines = 2,
                    overflow = TextOverflow.StartEllipsis
                )
            }
        }

        if (showHistory) {
            Spacer(Modifier.height(10.dp))
            GlassBox {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("HISTORY", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                    Spacer(Modifier.weight(1f))
                    if (model.calcHistory.isNotEmpty()) {
                        Text("Clear", style = MaterialTheme.typography.labelMedium, color = CA.Accent,
                            modifier = Modifier.clickable { model.calcHistory = emptyList() })
                    }
                }
                Spacer(Modifier.height(8.dp))
                if (model.calcHistory.isEmpty()) {
                    Text("No calculations yet.", style = MaterialTheme.typography.bodySmall, color = CA.Muted)
                } else {
                    LazyColumn(modifier = Modifier.heightIn(max = 160.dp)) {
                        items(model.calcHistory.take(20)) { (expr, res) ->
                            Column(
                                Modifier.fillMaxWidth().clickable {
                                    model.calcExpression = expr
                                    model.calcResult = res
                                    justEvaluated = true
                                    showHistory = false
                                }.padding(vertical = 6.dp)
                            ) {
                                Text(expr, style = MaterialTheme.typography.bodySmall, color = CA.Muted, textAlign = TextAlign.End, modifier = Modifier.fillMaxWidth())
                                Text("= $res", style = MaterialTheme.typography.titleMedium, color = CA.Text, textAlign = TextAlign.End, modifier = Modifier.fillMaxWidth())
                            }
                        }
                    }
                }
            }
        }

        Spacer(Modifier.weight(1f))
        Spacer(Modifier.height(10.dp))

        // Keypad
        val gap = 10.dp
        Column(verticalArrangement = Arrangement.spacedBy(gap)) {
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                MemKey("MC", active = model.calcHasMemory) { memoryClear() }
                MemKey("MR", active = model.calcHasMemory) { memoryRecall() }
                MemKey("M+", active = model.calcHasMemory) { memoryAdd() }
                MemKey("M-", active = model.calcHasMemory) { memorySubtract() }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                FuncKey("C", accent = true) { clearAll() }
                FuncKey("( )") { appendParen() }
                FuncKey("%") { applyPercent() }
                IconKey(Icons.Default.Backspace, "Backspace") { backspace() }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                NumKey("7") { appendDigit("7") }; NumKey("8") { appendDigit("8") }; NumKey("9") { appendDigit("9") }; OpKey("÷") { appendOperator("÷") }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                NumKey("4") { appendDigit("4") }; NumKey("5") { appendDigit("5") }; NumKey("6") { appendDigit("6") }; OpKey("×") { appendOperator("×") }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                NumKey("1") { appendDigit("1") }; NumKey("2") { appendDigit("2") }; NumKey("3") { appendDigit("3") }; OpKey("−") { appendOperator("-") }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                FuncKey("+/−") { toggleSign() }; NumKey("0") { appendDigit("0") }; NumKey(".") { appendDot() }; OpKey("+") { appendOperator("+") }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(gap)) {
                EqualsKey { doEquals() }
            }
        }
    }
}

private fun currentNumberSegment(expr: String): String {
    var i = expr.length - 1
    while (i >= 0 && (expr[i].isDigit() || expr[i] == '.')) i--
    return expr.substring(i + 1)
}

private fun splitCurrentNumber(expr: String): Pair<String, String> {
    var i = expr.length - 1
    while (i >= 0 && (expr[i].isDigit() || expr[i] == '.')) i--
    // include leading minus if it's unary
    if (i >= 0 && expr[i] == '-' && (i == 0 || expr[i - 1] in "(+×÷*/")) {
        return expr.substring(0, i) to expr.substring(i)
    }
    return expr.substring(0, i + 1) to expr.substring(i + 1)
}

private fun captureLastOp(expr: String): Pair<String, String>? {
    // find last binary operator not at start and not unary
    var i = expr.length - 1
    // skip trailing number
    while (i >= 0 && (expr[i].isDigit() || expr[i] == '.')) i--
    if (i <= 0) return null
    val op = expr[i].toString()
    if (op !in listOf("+", "-", "*", "/", "×", "÷")) return null
    val operand = expr.substring(i + 1)
    if (operand.isBlank()) return null
    // ensure it's binary (not unary minus)
    if (op == "-" && (i == 0 || expr[i - 1] in "(+×÷*/")) return null
    val opDisplay = when (op) { "*" -> "×"; "/" -> "÷"; else -> op }
    return opDisplay to operand
}

private fun currentValue(model: AppModel): BigDecimal? {
    val r = model.calcResult
    if (r.isNotBlank()) {
        val v = r.toBigDecimalOrNull()
        if (v != null) return v
    }
    val e = BasicCalc.evaluate(model.calcExpression)
    return e.value
}

@Composable
private fun RowScope.KeyBase(
    label: String? = null,
    icon: androidx.compose.ui.graphics.vector.ImageVector? = null,
    contentDesc: String? = null,
    bg: Color,
    fg: Color,
    border: Color = Color.Transparent,
    weight: Float = 1f,
    aspect: Float = 1.15f,
    onClick: () -> Unit
) {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val shape = RoundedCornerShape(18.dp)
    Box(
        modifier = Modifier
            .weight(weight)
            .aspectRatio(aspect)
            .clip(shape)
            .background(if (pressed) fg.copy(alpha = 0.12f) else bg, shape)
            .border(1.dp, if (pressed) fg.copy(alpha = 0.25f) else border, shape)
            .clickable(interactionSource = interaction, indication = null, onClick = onClick),
        contentAlignment = Alignment.Center
    ) {
        if (icon != null) {
            Icon(icon, contentDescription = contentDesc, tint = fg, modifier = Modifier.size(22.dp))
        } else {
            Text(label ?: "", style = MaterialTheme.typography.titleLarge.copy(fontSize = 22.sp, fontWeight = FontWeight.Medium), color = fg)
        }
    }
}

@Composable private fun RowScope.NumKey(label: String, onClick: () -> Unit) =
    KeyBase(label = label, bg = CA.GlassStrong, fg = CA.Text, border = CA.Border, onClick = onClick)

@Composable private fun RowScope.OpKey(label: String, onClick: () -> Unit) =
    KeyBase(label = label, bg = CA.AccentSoft, fg = CA.Accent, border = CA.Accent.copy(alpha = 0.25f), onClick = onClick)

@Composable private fun RowScope.FuncKey(label: String, accent: Boolean = false, onClick: () -> Unit) =
    KeyBase(label = label, bg = if (accent) CA.AccentSoft else CA.Glass, fg = if (accent) CA.Accent else CA.Muted, border = if (accent) CA.Accent.copy(alpha = 0.25f) else CA.Border, onClick = onClick)

@Composable private fun RowScope.IconKey(icon: androidx.compose.ui.graphics.vector.ImageVector, desc: String, onClick: () -> Unit) =
    KeyBase(icon = icon, contentDesc = desc, bg = CA.Glass, fg = CA.Muted, border = CA.Border, onClick = onClick)

@Composable private fun RowScope.MemKey(label: String, active: Boolean, onClick: () -> Unit) =
    KeyBase(label = label, bg = Color.Transparent, fg = if (active) CA.Accent else CA.Faint, border = Color.Transparent, aspect = 2.2f, onClick = onClick)

@Composable
private fun RowScope.EqualsKey(onClick: () -> Unit) {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val shape = RoundedCornerShape(18.dp)
    Box(
        modifier = Modifier
            .weight(1f)
            .height(64.dp)
            .clip(shape)
            .background(if (pressed) CA.Accent.copy(alpha = 0.85f) else CA.Accent, shape)
            .clickable(interactionSource = interaction, indication = null, onClick = onClick),
        contentAlignment = Alignment.Center
    ) {
        Text("=", style = MaterialTheme.typography.headlineMedium.copy(fontWeight = FontWeight.SemiBold), color = CA.Background)
    }
}

package com.antigem.cacalculator.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.ContentCopy
import androidx.compose.material.icons.filled.ExpandLess
import androidx.compose.material.icons.filled.ExpandMore
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.RestartAlt
import androidx.compose.material.icons.filled.Save
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.StarBorder
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.platform.LocalClipboardManager
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.AppModel
import com.antigem.cacalculator.engine.CalculatorEngine
import com.antigem.cacalculator.engine.CalcDef
import com.antigem.cacalculator.engine.FieldType
import com.antigem.cacalculator.engine.FormatCfg
import com.antigem.cacalculator.engine.TaxRules
import kotlinx.coroutines.delay

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun CalculatorScreen(model: AppModel, def: CalcDef, modifier: Modifier = Modifier) {
    val cfg = FormatCfg(precision = model.prefs.precision, indian = model.prefs.indianGrouping,
        currency = model.prefs.currency)
    val result = CalculatorEngine.evaluate(def, model.inputs, cfg)
    val favourite = def.id in model.favorites
    var showWorking by remember(def.id) { mutableStateOf(model.prefs.showWorking) }
    var toast by remember { mutableStateOf<String?>(null) }
    val clipboard = LocalClipboardManager.current

    LaunchedEffect(toast) {
        if (toast != null) {
            delay(1800)
            toast = null
        }
    }

    Box(modifier.fillMaxSize().background(CA.Background)) {
        LazyColumn(
            contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 28.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            item {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        Modifier.size(40.dp).clip(RoundedCornerShape(13.dp)).background(CA.Glass)
                            .border(1.dp, CA.Border, RoundedCornerShape(13.dp))
                            .clickable { model.close() },
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back", tint = CA.Text,
                            modifier = Modifier.size(19.dp))
                    }
                    Spacer(Modifier.weight(1f))
                    Icon(
                        imageVector = if (favourite) Icons.Default.Star else Icons.Default.StarBorder,
                        contentDescription = if (favourite) "Remove favourite" else "Add favourite",
                        tint = if (favourite) CA.Accent else CA.Muted,
                        modifier = Modifier.size(24.dp).clickable { model.toggleFavorite(def.id) }
                    )
                }
            }
            item {
                Text(def.name, style = MaterialTheme.typography.headlineMedium, color = CA.Text)
                Spacer(Modifier.height(6.dp))
                Text(def.category, style = MaterialTheme.typography.labelMedium, color = CA.Accent)
                Spacer(Modifier.height(8.dp))
                Text(def.description, style = MaterialTheme.typography.bodyMedium, color = CA.Muted)
            }
            if (def.formula.isNotBlank()) {
                item {
                    GlassBox {
                        Text("FORMULA", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                        Spacer(Modifier.height(6.dp))
                        Text(def.formula, style = MaterialTheme.typography.bodyMedium, color = CA.Text)
                    }
                }
            }
            item { SectionTitle("Inputs") }
            item {
                GlassBox {
                    Column(verticalArrangement = Arrangement.spacedBy(16.dp)) {
                        def.fields.forEach { field ->
                            when (field.type) {
                                FieldType.SELECT -> {
                                    Text(field.label, style = MaterialTheme.typography.labelMedium,
                                        color = CA.Muted)
                                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                        field.options.forEach { option ->
                                            val parts = option.split('|', limit = 2)
                                            val label = parts[0]
                                            val value = parts.getOrNull(1) ?: label
                                            val selected = (model.inputs[field.key] ?: field.default) == value
                                            val shape = RoundedCornerShape(12.dp)
                                            Text(
                                                label,
                                                style = MaterialTheme.typography.labelMedium,
                                                color = if (selected) CA.Background else CA.Muted,
                                                modifier = Modifier
                                                    .clip(shape)
                                                    .background(if (selected) CA.Accent else CA.Glass, shape)
                                                    .border(1.dp, if (selected) CA.Accent else CA.Border, shape)
                                                    .clickable { model.inputs[field.key] = value }
                                                    .padding(horizontal = 12.dp, vertical = 8.dp)
                                            )
                                        }
                                    }
                                }
                                else -> InputRow(def, field.key, field.label, field.unit, field.type, model)
                            }
                        }
                    }
                }
            }
            item { SectionTitle("Result") }
            item {
                val missingRequired = def.fields.any { f ->
                    f.type != FieldType.SELECT && (model.inputs[f.key] ?: "").isBlank()
                }
                GlassBox(strong = true) {
                    when {
                        missingRequired -> {
                            Text("Enter values to calculate", style = MaterialTheme.typography.titleMedium,
                                color = CA.Muted)
                            Spacer(Modifier.height(6.dp))
                            Text("Fill the required inputs above to see the result.",
                                style = MaterialTheme.typography.bodyMedium, color = CA.Faint)
                        }
                        result.error != null -> {
                            Text("Check your inputs", style = MaterialTheme.typography.titleMedium,
                                color = CA.Danger)
                            Spacer(Modifier.height(6.dp))
                            Text(result.error, style = MaterialTheme.typography.bodyMedium,
                                color = CA.Muted)
                        }
                        result.lines.isEmpty() -> {
                            Text("—", style = MaterialTheme.typography.titleLarge, color = CA.Faint)
                        }
                        else -> {
                            val primary = result.lines.first()
                            Text(primary.label.uppercase(), style = MaterialTheme.typography.labelMedium,
                                color = CA.Faint)
                            Spacer(Modifier.height(6.dp))
                            Text(primary.display, style = MaterialTheme.typography.displayLarge,
                                color = CA.Accent, maxLines = 1, overflow = TextOverflow.Ellipsis)
                            if (result.lines.size > 1) {
                                Spacer(Modifier.height(18.dp))
                                result.lines.drop(1).forEach { line ->
                                    Row {
                                        Text(line.label, style = MaterialTheme.typography.bodyMedium,
                                            color = CA.Muted, modifier = Modifier.weight(1f))
                                        Text(line.display, style = MaterialTheme.typography.titleMedium,
                                            color = CA.Text)
                                    }
                                    Spacer(Modifier.height(10.dp))
                                }
                            }
                        }
                    }
                }
            }
            item {
                val missingRequired = def.fields.any { f ->
                    f.type != FieldType.SELECT && (model.inputs[f.key] ?: "").isBlank()
                }
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    ActionButton("Copy", Icons.Default.ContentCopy, Modifier.weight(1f)) {
                        val text = if (!missingRequired && result.error == null) {
                            def.name + "\n" + result.lines.joinToString("\n") { "${it.label}: ${it.display}" } +
                                "\nFormula: ${def.formula}"
                        } else def.name
                        clipboard.setText(AnnotatedString(text))
                        toast = "Copied"
                    }
                    ActionButton("Save", Icons.Default.Save, Modifier.weight(1f)) {
                        if (!missingRequired && result.error == null) {
                            model.saveHistory(def, result)
                            toast = "Saved to history"
                        } else toast = "Nothing to save"
                    }
                    ActionButton("Reset", Icons.Default.RestartAlt, Modifier.weight(1f)) {
                        model.inputs.clear()
                        def.fields.forEach { f ->
                            // Reset clears inputs (empty) but preserves genuine select defaults.
                            model.inputs[f.key] = if (f.type == FieldType.SELECT) f.default else ""
                        }
                        toast = "Inputs reset"
                    }
                }
            }
            item {
                val shape = RoundedCornerShape(16.dp)
                Row(
                    modifier = Modifier.fillMaxWidth().background(CA.Glass, shape)
                        .clickable { showWorking = !showWorking }.padding(16.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text("Working notes", style = MaterialTheme.typography.titleMedium,
                        color = CA.Text, modifier = Modifier.weight(1f))
                    Icon(if (showWorking) Icons.Default.ExpandLess else Icons.Default.ExpandMore,
                        contentDescription = null, tint = CA.Muted, modifier = Modifier.size(20.dp))
                }
                if (showWorking) {
                    Spacer(Modifier.height(8.dp))
                    GlassBox {
                        result.steps.forEachIndexed { i, step ->
                            if (i > 0) Spacer(Modifier.height(8.dp))
                            Text(step, style = MaterialTheme.typography.bodyMedium, color = CA.Muted)
                        }
                    }
                }
            }
            if (def.note.isNotBlank()) {
                item {
                    Row(modifier = Modifier.fillMaxWidth().background(CA.Glass, RoundedCornerShape(16.dp))
                        .padding(16.dp)) {
                        Icon(Icons.Default.Info, contentDescription = null, tint = CA.Accent,
                            modifier = Modifier.size(18.dp))
                        Spacer(Modifier.width(10.dp))
                        Text(def.note, style = MaterialTheme.typography.bodySmall, color = CA.Muted)
                    }
                }
            }
            val ruleDefIds = setOf("tax_liability", "rebate")
            if (def.id in ruleDefIds) {
                item {
                    val fy = (model.inputs["fy"] ?: "2").toIntOrNull() ?: 2
                    val regime = (model.inputs["regime"] ?: "1").toIntOrNull() ?: 1
                    val rule = TaxRules.rule(fy, regime)
                    Text("Rule set: ${rule.fy} · ${rule.regime}\n${rule.source}",
                        style = MaterialTheme.typography.bodySmall, color = CA.Faint)
                }
            }
        }
        if (toast != null) {
            Box(
                Modifier.align(Alignment.BottomCenter).padding(bottom = 26.dp)
                    .clip(RoundedCornerShape(20.dp)).background(CA.Surface)
                    .border(1.dp, CA.Border, RoundedCornerShape(20.dp))
                    .padding(horizontal = 18.dp, vertical = 11.dp)
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Default.Check, contentDescription = null, tint = CA.Good,
                        modifier = Modifier.size(16.dp))
                    Spacer(Modifier.width(8.dp))
                    Text(toast!!, style = MaterialTheme.typography.labelMedium, color = CA.Text)
                }
            }
        }
    }
}

@Composable
private fun InputRow(
    def: CalcDef,
    key: String,
    label: String,
    unit: String,
    type: FieldType,
    model: AppModel
) {
    val value = model.inputs[key] ?: ""
    val placeholder = when (type) {
        FieldType.DATE -> "YYYYMMDD"
        FieldType.NUMBER -> "Enter $label".replace("Enter Enter", "Enter")
        else -> "Enter $label"
    }
    Text(label, style = MaterialTheme.typography.labelMedium, color = CA.Muted)
    Spacer(Modifier.height(6.dp))
    val shape = RoundedCornerShape(12.dp)
    Row(
        modifier = Modifier.fillMaxWidth().background(CA.GlassStrong, shape)
            .border(1.dp, CA.Border, shape).padding(horizontal = 14.dp, vertical = 11.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(Modifier.weight(1f)) {
            if (value.isBlank()) {
                Text(placeholder, style = MaterialTheme.typography.bodyLarge, color = CA.Faint)
            }
            BasicTextField(
                value = value,
                onValueChange = { model.inputs[key] = it },
                modifier = Modifier.fillMaxWidth(),
                singleLine = true,
                keyboardOptions = KeyboardOptions(
                    keyboardType = if (type == FieldType.NUMBER || type == FieldType.DATE)
                        KeyboardType.Decimal else KeyboardType.Text
                ),
                textStyle = MaterialTheme.typography.titleMedium.copy(color = CA.Text),
                cursorBrush = SolidColor(CA.Accent)
            )
        }
        if (unit.isNotBlank()) {
            Spacer(Modifier.width(8.dp))
            Text(unit, style = MaterialTheme.typography.labelMedium, color = CA.Faint)
        }
    }
    if (type == FieldType.DATE) {
        Spacer(Modifier.height(4.dp))
        Text("Enter as YYYYMMDD", style = MaterialTheme.typography.bodySmall, color = CA.Faint)
    }
}

@Composable
private fun ActionButton(
    label: String,
    icon: androidx.compose.ui.graphics.vector.ImageVector,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    val shape = RoundedCornerShape(14.dp)
    Row(
        modifier = modifier.clip(shape).background(CA.Glass, shape)
            .border(1.dp, CA.Border, shape).clickable(onClick = onClick)
            .padding(vertical = 11.dp),
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(icon, contentDescription = null, tint = CA.Muted, modifier = Modifier.size(15.dp))
        Spacer(Modifier.width(6.dp))
        Text(label, style = MaterialTheme.typography.labelMedium, color = CA.Text)
    }
}

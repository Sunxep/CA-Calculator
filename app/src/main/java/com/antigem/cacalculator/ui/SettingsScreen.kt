package com.antigem.cacalculator.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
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
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.AppModel
import com.antigem.cacalculator.Catalog

@Composable
fun SettingsScreen(model: AppModel, modifier: Modifier = Modifier) {
    val homeDefs = Catalog.home(model.homeOrder)

    LazyColumn(
        modifier = modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 28.dp, bottom = 120.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        item { ScreenHeading("Settings", "Formatting, home layout and local data.") }

        item {
            GlassBox {
                Text("RESULT FORMAT", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                Spacer(Modifier.height(12.dp))
                Text("Decimal places", style = MaterialTheme.typography.titleMedium, color = CA.Text)
                Spacer(Modifier.height(10.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf(0, 2, 4).forEach { p ->
                        val selected = model.prefs.precision == p
                        val shape = RoundedCornerShape(12.dp)
                        Text(
                            p.toString(),
                            style = MaterialTheme.typography.labelMedium,
                            color = if (selected) CA.Background else CA.Muted,
                            modifier = Modifier
                                .clip(shape)
                                .background(if (selected) CA.Accent else CA.Glass, shape)
                                .border(1.dp, if (selected) CA.Accent else CA.Border, shape)
                                .clickable { model.updatePrefs { it.copy(precision = p) } }
                                .padding(horizontal = 22.dp, vertical = 8.dp)
                        )
                    }
                }
                Spacer(Modifier.height(18.dp))
                SettingToggle("Indian digit grouping", "1,23,456.78", model.prefs.indianGrouping) {
                    model.updatePrefs { it.copy(indianGrouping = it.indianGrouping.not()) }
                }
                Spacer(Modifier.height(14.dp))
                SettingToggle("Open working notes by default", "Show step-by-step calculations",
                    model.prefs.showWorking) {
                        model.updatePrefs { it.copy(showWorking = it.showWorking.not()) }
                    }
                Spacer(Modifier.height(16.dp))
                Text("Currency label", style = MaterialTheme.typography.labelMedium, color = CA.Muted)
                Spacer(Modifier.height(6.dp))
                val shape = RoundedCornerShape(12.dp)
                Box(
                    Modifier.fillMaxWidth().background(CA.GlassStrong, shape)
                        .border(1.dp, CA.Border, shape).padding(horizontal = 14.dp, vertical = 10.dp)
                ) {
                    BasicTextField(
                        value = model.prefs.currency,
                        onValueChange = { value ->
                            model.updatePrefs { it.copy(currency = value.uppercase().take(6)) }
                        },
                        singleLine = true,
                        textStyle = MaterialTheme.typography.titleMedium.copy(color = CA.Text),
                        cursorBrush = SolidColor(CA.Accent)
                    )
                }
            }
        }

        item {
            GlassBox {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("HOME ORDER", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                    Spacer(Modifier.weight(1f))
                    Text("Reset", style = MaterialTheme.typography.labelMedium, color = CA.Accent,
                        modifier = Modifier.clickable { model.resetHomeOrder() })
                }
                Spacer(Modifier.height(8.dp))
                Text("Use the arrows to reorder the everyday calculators.",
                    style = MaterialTheme.typography.bodySmall, color = CA.Muted)
            }
        }
        items(homeDefs) { def ->
            val index = homeDefs.indexOf(def)
            Row(
                modifier = Modifier.fillMaxWidth().background(CA.Glass, RoundedCornerShape(14.dp))
                    .padding(horizontal = 14.dp, vertical = 10.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text("${index + 1}.", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                Spacer(Modifier.width(10.dp))
                Text(def.name, style = MaterialTheme.typography.bodyMedium, color = CA.Text,
                    maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
                Icon(Icons.Default.KeyboardArrowUp, contentDescription = "Move up", tint = CA.Muted,
                    modifier = Modifier.size(22.dp).clickable { model.moveHome(def.id, -1) })
                Icon(Icons.Default.KeyboardArrowDown, contentDescription = "Move down", tint = CA.Muted,
                    modifier = Modifier.size(22.dp).clickable { model.moveHome(def.id, 1) })
            }
        }

        item {
            GlassBox {
                Text("DATA", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                Spacer(Modifier.height(12.dp))
                SmallButton("Clear history", onClick = { model.clearHistory() })
                Spacer(Modifier.height(10.dp))
                SmallButton("Remove all favourites", onClick = {
                    model.favorites.toList().forEach { model.toggleFavorite(it) }
                })
            }
        }

        item {
            GlassBox {
                Text("ABOUT", style = MaterialTheme.typography.labelMedium, color = CA.Faint)
                Spacer(Modifier.height(10.dp))
                Text("CA Calculator 1.0 · ${Catalog.all.size} calculators",
                    style = MaterialTheme.typography.bodyMedium, color = CA.Text)
                Spacer(Modifier.height(6.dp))
                Text("Fully offline. Your inputs and history never leave this device. Tax rules are versioned for FY 2024-25 and FY 2025-26; verify against the Finance Act before filing.",
                    style = MaterialTheme.typography.bodySmall, color = CA.Muted)
            }
        }
    }
}

@Composable
private fun SettingToggle(title: String, subtitle: String, checked: Boolean, onChange: () -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.titleMedium, color = CA.Text)
            Spacer(Modifier.height(2.dp))
            Text(subtitle, style = MaterialTheme.typography.bodySmall, color = CA.Muted)
        }
        Spacer(Modifier.width(12.dp))
        val shape = RoundedCornerShape(20.dp)
        Box(
            Modifier.size(width = 46.dp, height = 26.dp).clip(shape)
                .background(if (checked) CA.AccentSoft else CA.GlassStrong, shape)
                .border(1.dp, if (checked) CA.Accent else CA.Border, shape)
                .clickable(onClick = onChange),
            contentAlignment = if (checked) Alignment.CenterEnd else Alignment.CenterStart
        ) {
            Box(
                Modifier.size(20.dp).padding(3.dp).clip(RoundedCornerShape(50))
                    .background(if (checked) CA.Accent else CA.Faint)
            )
        }
    }
}

package com.antigem.cacalculator.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.History
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.AppModel
import com.antigem.cacalculator.Catalog

@Composable
fun HistoryScreen(model: AppModel, modifier: Modifier = Modifier) {
    var confirmClear by remember { mutableStateOf(false) }

    LazyColumn(
        modifier = modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 28.dp, bottom = 120.dp)
    ) {
        item {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    ScreenHeading("History", "Saved calculations, stored only on this device.")
                }
            }
            if (model.history.isNotEmpty()) {
                Spacer(Modifier.height(8.dp))
                SectionTitle("${model.history.size} saved", "Clear all") { confirmClear = true }
            }
        }
        if (model.history.isEmpty()) {
            item {
                EmptyState("Nothing saved yet", "Open a calculator, then tap Save to keep a result here.",
                    Icons.Default.History)
            }
        }
        items(model.history) { entry ->
            val def = Catalog.byId[entry.calcId]
            if (def != null) {
                GlassBox(onClick = { model.open(def, entry.inputs) }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(entry.calcName, style = MaterialTheme.typography.titleMedium,
                                color = CA.Text)
                            Spacer(Modifier.height(4.dp))
                            Text(entry.summary, style = MaterialTheme.typography.bodySmall,
                                color = CA.Muted, maxLines = 2, overflow = TextOverflow.Ellipsis)
                            Spacer(Modifier.height(6.dp))
                            Text(dateLabel(entry.time), style = MaterialTheme.typography.bodySmall,
                                color = CA.Faint)
                        }
                        Spacer(Modifier.width(10.dp))
                        Icon(Icons.Default.Delete, contentDescription = "Delete entry",
                            tint = CA.Faint, modifier = Modifier.size(20.dp)
                                .clickable { model.removeHistory(entry.key) })
                    }
                }
            }
        }
    }

    if (confirmClear) {
        AlertDialog(
            onDismissRequest = { confirmClear = false },
            title = { Text("Clear all history?", color = CA.Text) },
            text = { Text("This removes every saved calculation from this device.", color = CA.Muted) },
            confirmButton = {
                TextButton(onClick = { model.clearHistory(); confirmClear = false }) {
                    Text("Clear", color = CA.Danger)
                }
            },
            dismissButton = {
                TextButton(onClick = { confirmClear = false }) { Text("Cancel", color = CA.Muted) }
            },
            containerColor = CA.Surface
        )
    }
}

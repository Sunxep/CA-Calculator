package com.antigem.cacalculator.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.AppModel
import com.antigem.cacalculator.Catalog
import com.antigem.cacalculator.Tab
import com.antigem.cacalculator.engine.CalcDef

@Composable
fun HomeScreen(model: AppModel, modifier: Modifier = Modifier) {
    val basics = Catalog.home(model.homeOrder)
    val recent = model.history.take(3)
    val favorites = model.favorites.mapNotNull { Catalog.byId[it] }.take(4)

    LazyColumn(
        modifier = modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 28.dp, bottom = 120.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        item {
            ScreenHeading("CA Calculator", "Every calculation, with its working. Offline.")
        }
        item {
            GlassBox(onClick = { model.selectTab(Tab.Calculators) }) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Default.Search, contentDescription = null, tint = CA.Muted,
                        modifier = Modifier.size(20.dp))
                    Spacer(Modifier.size(12.dp))
                    Column {
                        Text("Search calculators", style = MaterialTheme.typography.titleMedium,
                            color = CA.Text)
                        Text("${Catalog.all.size} tools · try “BEP”, “WDV”, “ROI”",
                            style = MaterialTheme.typography.bodySmall, color = CA.Muted)
                    }
                }
            }
        }
        item { SectionTitle("Everyday") }
        items(basics.chunked(2)) { row ->
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                row.forEach { def ->
                    Box(Modifier.weight(1f)) { BasicTile(def, onClick = { model.open(def) }) }
                }
            }
        }
        if (favorites.isNotEmpty()) {
            item { SectionTitle("Favourites") }
            items(favorites.chunked(2)) { row ->
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    row.forEach { def ->
                        Box(Modifier.weight(1f)) { BasicTile(def, onClick = { model.open(def) }) }
                    }
                }
            }
        }
        if (recent.isNotEmpty()) {
            item { SectionTitle("Recently used", "See all", onAction = { model.selectTab(Tab.History) }) }
            items(recent) { entry ->
                val def = Catalog.byId[entry.calcId]
                if (def != null) {
                    GlassBox(onClick = { model.open(def, entry.inputs) }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Text(entry.calcName, style = MaterialTheme.typography.titleMedium,
                                    color = CA.Text)
                                Spacer(Modifier.height(4.dp))
                                Text(entry.summary, style = MaterialTheme.typography.bodySmall,
                                    color = CA.Muted, maxLines = 1, overflow = TextOverflow.Ellipsis)
                            }
                            Text(dateLabel(entry.time), style = MaterialTheme.typography.bodySmall,
                                color = CA.Faint)
                        }
                    }
                }
            }
        }
        item {
            Text("All data stays on this device. No account, no internet, no tracking.",
                style = MaterialTheme.typography.bodySmall, color = CA.Faint,
                modifier = Modifier.padding(vertical = 8.dp))
        }
    }
}

@Composable
private fun BasicTile(def: CalcDef, onClick: () -> Unit) {
    val shape = RoundedCornerShape(20.dp)
    Column(
        modifier = Modifier
            .background(CA.Glass, shape)
            .clickable(onClick = onClick)
            .padding(16.dp)
    ) {
        Box(
            Modifier.size(34.dp).background(CA.GlassStrong, RoundedCornerShape(10.dp)),
            contentAlignment = Alignment.Center
        ) {
            Text(def.name.take(2).uppercase(), style = MaterialTheme.typography.labelMedium,
                color = CA.Accent)
        }
        Spacer(Modifier.height(12.dp))
        Text(def.name, style = MaterialTheme.typography.titleMedium, color = CA.Text,
            maxLines = 2, overflow = TextOverflow.Ellipsis)
        Spacer(Modifier.height(4.dp))
        Text(def.description, style = MaterialTheme.typography.bodySmall, color = CA.Muted,
            maxLines = 2, overflow = TextOverflow.Ellipsis)
    }
}

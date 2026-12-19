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
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.StarBorder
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
import com.antigem.cacalculator.engine.CalcDef

@Composable
fun CalculatorsScreen(model: AppModel, modifier: Modifier = Modifier) {
    val results = Catalog.search(model.query, model.category)
    val showGrouped = model.query.isBlank() && model.category == "All"

    LazyColumn(
        modifier = modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 28.dp, bottom = 120.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        item {
            ScreenHeading("Max CA", "The complete accounting library, searchable by name or abbreviation.")
        }
        item { SearchField(model) }
        item {
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                item { CategoryChip("All", model.category == "All") { model.category = "All" } }
                items(Catalog.categories) { cat ->
                    CategoryChip(cat, model.category == cat) { model.category = cat }
                }
            }
        }
        item {
            Text("${results.size} calculator${if (results.size == 1) "" else "s"}",
                style = MaterialTheme.typography.bodySmall, color = CA.Faint)
        }

        if (showGrouped) {
            Catalog.categories.forEach { category ->
                val defs = Catalog.forCategory(category)
                item { Spacer(Modifier.height(4.dp)); SectionTitle(category, "${defs.size}") }
                items(defs) { def -> CalculatorRow(def, model) }
            }
        } else {
            if (results.isEmpty()) {
                item { EmptyState("No match", "Try a shorter term, a category, or a tag like “BEP”.") }
            }
            items(results) { def -> CalculatorRow(def, model) }
        }
    }
}

@Composable
private fun SearchField(model: AppModel) {
    val shape = RoundedCornerShape(16.dp)
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .background(CA.Glass, shape)
            .border(1.dp, CA.Border, shape)
            .padding(horizontal = 14.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(Icons.Default.Search, contentDescription = null, tint = CA.Muted,
            modifier = Modifier.size(18.dp))
        Spacer(Modifier.width(10.dp))
        BasicTextField(
            value = model.query,
            onValueChange = { model.query = it },
            modifier = Modifier.weight(1f),
            singleLine = true,
            textStyle = MaterialTheme.typography.bodyLarge.copy(color = CA.Text),
            cursorBrush = SolidColor(CA.Accent),
            decorationBox = { inner ->
                Box {
                    if (model.query.isBlank()) {
                        Text("Search “GST inclusive”, “WDV”, “ROI”…",
                            style = MaterialTheme.typography.bodyMedium, color = CA.Faint)
                    }
                    inner()
                }
            }
        )
        if (model.query.isNotBlank()) {
            Spacer(Modifier.width(8.dp))
            Icon(Icons.Default.Close, contentDescription = "Clear search", tint = CA.Muted,
                modifier = Modifier.size(18.dp).clickable { model.query = "" })
        }
    }
}

@Composable
private fun CategoryChip(label: String, selected: Boolean, onClick: () -> Unit) {
    val shape = RoundedCornerShape(14.dp)
    Text(
        label,
        style = MaterialTheme.typography.labelMedium,
        color = if (selected) CA.Background else CA.Muted,
        modifier = Modifier
            .clip(shape)
            .background(if (selected) CA.Accent else CA.Glass, shape)
            .border(1.dp, if (selected) CA.Accent else CA.Border, shape)
            .clickable(onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 9.dp)
    )
}

@Composable
private fun CalculatorRow(def: CalcDef, model: AppModel) {
    val favourite = def.id in model.favorites
    GlassBox(onClick = { model.open(def) }) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(def.name, style = MaterialTheme.typography.titleMedium, color = CA.Text)
                Spacer(Modifier.height(4.dp))
                Text(def.description, style = MaterialTheme.typography.bodySmall, color = CA.Muted,
                    maxLines = 2, overflow = TextOverflow.Ellipsis)
                if (def.tags.isNotBlank()) {
                    Spacer(Modifier.height(6.dp))
                    Text(def.tags.split(Regex("\\s+")).take(4).joinToString(" · "),
                        style = MaterialTheme.typography.bodySmall, color = CA.Faint,
                        maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            }
            Spacer(Modifier.width(10.dp))
            Icon(
                imageVector = if (favourite) Icons.Default.Star else Icons.Default.StarBorder,
                contentDescription = if (favourite) "Remove favourite" else "Add favourite",
                tint = if (favourite) CA.Accent else CA.Faint,
                modifier = Modifier
                    .size(22.dp)
                    .clickable { model.toggleFavorite(def.id) }
            )
        }
    }
}

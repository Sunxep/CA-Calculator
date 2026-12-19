package com.antigem.cacalculator.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material.icons.filled.History
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.Tab
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter

@Composable
fun GlassBox(
    modifier: Modifier = Modifier,
    onClick: (() -> Unit)? = null,
    strong: Boolean = false,
    content: @Composable ColumnScope.() -> Unit
) {
    val shape = RoundedCornerShape(20.dp)
    var m = modifier
        .fillMaxWidth()
        .background(if (strong) CA.GlassStrong else CA.Glass, shape)
        .border(1.dp, CA.Border, shape)
    if (onClick != null) m = m.clickable(onClick = onClick)
    Box(m.padding(18.dp)) {
        Column(content = content)
    }
}

@Composable
fun ScreenHeading(title: String, subtitle: String) {
    Text(title, style = MaterialTheme.typography.displayLarge, color = CA.Text)
    Spacer(Modifier.height(6.dp))
    Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = CA.Muted)
}

@Composable
fun SectionTitle(title: String, action: String? = null, onAction: (() -> Unit)? = null) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Text(title, style = MaterialTheme.typography.titleMedium, color = CA.Text,
            fontWeight = FontWeight.SemiBold)
        Spacer(Modifier.weight(1f))
        if (action != null) {
            Text(action, style = MaterialTheme.typography.labelMedium, color = CA.Accent,
                modifier = Modifier.clickable { onAction?.invoke() })
        }
    }
}

@Composable
fun SmallButton(
    label: String,
    icon: ImageVector? = null,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    active: Boolean = false
) {
    val shape = RoundedCornerShape(12.dp)
    Row(
        modifier = modifier
            .clip(shape)
            .background(if (active) CA.AccentSoft else CA.Glass, shape)
            .border(1.dp, if (active) CA.Accent.copy(alpha = 0.5f) else CA.Border, shape)
            .clickable(onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center
    ) {
        if (icon != null) {
            Icon(icon, contentDescription = null, tint = if (active) CA.Accent else CA.Muted,
                modifier = Modifier.size(16.dp))
            Spacer(Modifier.width(7.dp))
        }
        Text(label, style = MaterialTheme.typography.labelMedium,
            color = if (active) CA.Accent else CA.Text)
    }
}

@Composable
fun FloatingTabs(current: Tab, onSelect: (Tab) -> Unit, modifier: Modifier = Modifier) {
    val shape = RoundedCornerShape(30.dp)
    Row(
        modifier = modifier
            .fillMaxWidth()
            .background(CA.GlassStrong, shape)
            .border(1.dp, CA.Border, shape)
            .padding(horizontal = 6.dp, vertical = 8.dp),
        horizontalArrangement = Arrangement.SpaceEvenly,
        verticalAlignment = Alignment.CenterVertically
    ) {
        Tab.entries.forEach { tab ->
            val selected = tab == current
            val icon = when (tab) {
                Tab.Calculator -> Icons.Default.Calculate
                Tab.BasicCA -> Icons.Default.Home
                Tab.MaxCA -> Icons.Default.Calculate
                Tab.History -> Icons.Default.History
                Tab.Settings -> Icons.Default.Settings
            }
            val label = when (tab) {
                Tab.Calculator -> "Calculator"
                Tab.BasicCA -> "Basic CA"
                Tab.MaxCA -> "Max CA"
                Tab.History -> "History"
                Tab.Settings -> "Settings"
            }
            Column(
                modifier = Modifier
                    .weight(1f)
                    .clip(RoundedCornerShape(18.dp))
                    .background(if (selected) CA.AccentSoft else androidx.compose.ui.graphics.Color.Transparent)
                    .clickable { onSelect(tab) }
                    .padding(horizontal = 4.dp, vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Icon(icon, contentDescription = label,
                    tint = if (selected) CA.Accent else CA.Faint,
                    modifier = Modifier.size(20.dp))
                Spacer(Modifier.height(4.dp))
                Text(label, style = MaterialTheme.typography.labelMedium,
                    color = if (selected) CA.Text else CA.Faint,
                    maxLines = 1)
            }
        }
    }
}

@Composable
fun EmptyState(title: String, message: String, icon: ImageVector = Icons.Default.Search) {
    Column(
        modifier = Modifier.fillMaxWidth().padding(vertical = 56.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Icon(icon, contentDescription = null, tint = CA.Faint, modifier = Modifier.size(34.dp))
        Spacer(Modifier.height(14.dp))
        Text(title, style = MaterialTheme.typography.titleLarge, color = CA.Text)
        Spacer(Modifier.height(6.dp))
        Text(message, style = MaterialTheme.typography.bodyMedium, color = CA.Muted)
    }
}

fun dateLabel(time: Long): String = try {
    Instant.ofEpochMilli(time).atZone(ZoneId.systemDefault())
        .format(DateTimeFormatter.ofPattern("dd MMM, HH:mm"))
} catch (_: Exception) {
    "Earlier"
}

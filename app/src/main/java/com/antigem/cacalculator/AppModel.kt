package com.antigem.cacalculator

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import com.antigem.cacalculator.engine.CalcDef
import com.antigem.cacalculator.engine.CalcResult

enum class Tab { Calculator, BasicCA, MaxCA, History, Settings }

/** Small, explicit state holder. Everything is backed by local storage. */
class AppModel(private val store: Store) {
    var tab by mutableStateOf(Tab.Calculator)
        private set
    var query by mutableStateOf("")
    var category by mutableStateOf("All")
    var openCalc by mutableStateOf<CalcDef?>(null)
        private set
    var session by mutableIntStateOf(0)
        private set
    var prefs by mutableStateOf(store.prefsState)
        private set
    var favorites by mutableStateOf(store.favoriteIds())
        private set
    var history by mutableStateOf(store.history())
        private set
    var homeOrder by mutableStateOf(store.homeOrder())
        private set
    val inputs = mutableStateMapOf<String, String>()

    // Standard calculator state (preserved across tab switches)
    var calcExpression by mutableStateOf("")
    var calcResult by mutableStateOf("")
    var calcMemory by mutableStateOf(0.0)
    var calcHasMemory by mutableStateOf(false)
    var calcHistory by mutableStateOf(listOf<Pair<String, String>>())

    fun selectTab(next: Tab) {
        tab = next
        openCalc = null
    }

    fun open(def: CalcDef, saved: Map<String, String>? = null) {
        inputs.clear()
        def.fields.forEach { f ->
            inputs[f.key] = when {
                saved != null -> saved[f.key] ?: ""
                // Keep genuine predefined settings (select options) as their default; everything else starts empty.
                f.type == com.antigem.cacalculator.engine.FieldType.SELECT -> f.default
                else -> ""
            }
        }
        openCalc = def
        session++
    }

    fun close() { openCalc = null }

    fun toggleFavorite(id: String) { favorites = store.toggleFavorite(id) }

    fun updatePrefs(change: (Prefs) -> Prefs) {
        val next = change(prefs)
        prefs = next
        store.prefsState = next
    }

    fun saveHistory(def: CalcDef, result: CalcResult) {
        val summary = result.lines.take(2).joinToString(" · ") { "${it.label}: ${it.display}" }
        val entry = HistoryEntry(
            key = "${System.currentTimeMillis()}-${def.id}",
            calcId = def.id,
            calcName = def.name,
            inputs = inputs.toMap(),
            summary = summary,
            time = System.currentTimeMillis()
        )
        history = store.addHistory(entry)
    }

    fun removeHistory(key: String) { history = store.removeHistory(key) }

    fun clearHistory() { history = store.clearHistory() }

    fun moveHome(id: String, delta: Int) {
        val list = Catalog.home(homeOrder).map { it.id }.toMutableList()
        val from = list.indexOf(id)
        val to = from + delta
        if (from < 0 || to < 0 || to >= list.size) return
        list[from] = list[to].also { list[to] = id }
        homeOrder = list
        store.saveHomeOrder(list)
    }

    fun resetHomeOrder() {
        homeOrder = emptyList()
        store.saveHomeOrder(emptyList())
    }
}

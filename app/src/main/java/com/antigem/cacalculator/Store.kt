package com.antigem.cacalculator

import android.content.Context
import androidx.core.content.edit
import org.json.JSONArray
import org.json.JSONObject

data class Prefs(
    val precision: Int = 2,
    val indianGrouping: Boolean = true,
    val currency: String = "INR",
    val showWorking: Boolean = true
)

data class HistoryEntry(
    val key: String,
    val calcId: String,
    val calcName: String,
    val inputs: Map<String, String>,
    val summary: String,
    val time: Long
)

/** All persistence is local and private to the app. No network, no accounts. */
class Store(context: Context) {
    private val prefs = context.getSharedPreferences("ca_calculator_prefs", Context.MODE_PRIVATE)

    var prefsState: Prefs
        get() = Prefs(
            precision = prefs.getInt("precision", 2).coerceIn(0, 4),
            indianGrouping = prefs.getBoolean("indian", true),
            currency = prefs.getString("currency", "INR")?.takeIf { it.isNotBlank() } ?: "INR",
            showWorking = prefs.getBoolean("working", true)
        )
        set(value) = prefs.edit {
            putInt("precision", value.precision.coerceIn(0, 4))
            putBoolean("indian", value.indianGrouping)
            putString("currency", value.currency.trim().uppercase())
            putBoolean("working", value.showWorking)
        }

    fun favoriteIds(): Set<String> =
        prefs.getStringSet("favorites", emptySet()) ?: emptySet()

    fun toggleFavorite(id: String): Set<String> {
        val current = favoriteIds().toMutableSet()
        if (!current.remove(id)) current.add(id)
        prefs.edit { putStringSet("favorites", current) }
        return current
    }

    fun homeOrder(): List<String> =
        prefs.getString("home_order", null)?.split('|')?.filter { it.isNotBlank() } ?: emptyList()

    fun saveHomeOrder(ids: List<String>) = prefs.edit { putString("home_order", ids.joinToString("|")) }

    fun history(): List<HistoryEntry> {
        val raw = prefs.getString("history", null) ?: return emptyList()
        return try {
            val arr = JSONArray(raw)
            (0 until arr.length()).mapNotNull { i ->
                val o = arr.getJSONObject(i)
                val inputsObj = o.optJSONObject("inputs") ?: JSONObject()
                val names = inputsObj.names()
                val inputs = if (names == null) emptyMap() else (0 until names.length()).associate {
                    val k = names.getString(it)
                    k to inputsObj.optString(k, "")
                }
                HistoryEntry(
                    key = o.optString("key", ""),
                    calcId = o.optString("calcId", ""),
                    calcName = o.optString("calcName", "Calculator"),
                    inputs = inputs,
                    summary = o.optString("summary", ""),
                    time = o.optLong("time", 0L)
                )
            }
        } catch (_: Exception) {
            emptyList()
        }
    }

    fun addHistory(entry: HistoryEntry): List<HistoryEntry> {
        val updated = (listOf(entry) + history().filterNot { it.key == entry.key }).take(100)
        saveHistory(updated)
        return updated
    }

    fun removeHistory(key: String): List<HistoryEntry> {
        val updated = history().filterNot { it.key == key }
        saveHistory(updated)
        return updated
    }

    fun clearHistory(): List<HistoryEntry> {
        prefs.edit { remove("history") }
        return emptyList()
    }

    private fun saveHistory(entries: List<HistoryEntry>) {
        val arr = JSONArray()
        entries.forEach { e ->
            val o = JSONObject()
            o.put("key", e.key)
            o.put("calcId", e.calcId)
            o.put("calcName", e.calcName)
            o.put("summary", e.summary)
            o.put("time", e.time)
            val inputsObj = JSONObject()
            e.inputs.forEach { (k, v) -> inputsObj.put(k, v) }
            o.put("inputs", inputsObj)
            arr.put(o)
        }
        prefs.edit { putString("history", arr.toString()) }
    }
}

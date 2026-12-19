package com.antigem.cacalculator

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.antigem.cacalculator.ui.CalculatorScreen
import com.antigem.cacalculator.ui.CalculatorsScreen
import com.antigem.cacalculator.ui.FloatingTabs
import com.antigem.cacalculator.ui.HistoryScreen
import com.antigem.cacalculator.ui.HomeScreen
import com.antigem.cacalculator.ui.SettingsScreen
import com.antigem.cacalculator.ui.StandardCalculatorScreen
import com.antigem.cacalculator.ui.CA

@Composable
fun CAApp(model: AppModel) {
    BackHandler(enabled = model.openCalc != null) { model.close() }

    Box(Modifier.fillMaxSize().background(CA.Background)) {
        val def = model.openCalc
        if (def == null) {
            Box(Modifier.fillMaxSize().statusBarsPadding()) {
                when (model.tab) {
                    Tab.Calculator -> StandardCalculatorScreen(model)
                    Tab.BasicCA -> HomeScreen(model)
                    Tab.MaxCA -> CalculatorsScreen(model)
                    Tab.History -> HistoryScreen(model)
                    Tab.Settings -> SettingsScreen(model)
                }
            }
            Box(
                Modifier.align(Alignment.BottomCenter).navigationBarsPadding()
                    .padding(horizontal = 16.dp, vertical = 12.dp)
            ) {
                FloatingTabs(model.tab, onSelect = { model.selectTab(it) })
            }
        } else {
            CalculatorScreen(model, def, Modifier.statusBarsPadding())
        }
    }
}

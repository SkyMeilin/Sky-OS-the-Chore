package org.skyos.app

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@Composable
fun App() {
    MaterialTheme {
        Surface(modifier = Modifier.fillMaxSize()) {
            BoxWithConstraints(modifier = Modifier.fillMaxSize()) {
                val compact = maxWidth < 840.dp
                val contentModifier = Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(if (compact) 20.dp else 32.dp)

                if (compact) {
                    Column(
                        modifier = contentModifier,
                        verticalArrangement = Arrangement.spacedBy(16.dp),
                    ) {
                        Header()
                        ConnectionCard()
                        FrameworkCard()
                    }
                } else {
                    Row(
                        modifier = contentModifier,
                        horizontalArrangement = Arrangement.spacedBy(24.dp),
                    ) {
                        Column(
                            modifier = Modifier.weight(1f),
                            verticalArrangement = Arrangement.spacedBy(16.dp),
                        ) {
                            Header()
                            FrameworkCard()
                        }
                        Column(
                            modifier = Modifier.width(320.dp),
                            verticalArrangement = Arrangement.spacedBy(16.dp),
                        ) {
                            ConnectionCard()
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun Header() {
    Column {
        Text("SkyOS", style = MaterialTheme.typography.headlineLarge)
        Spacer(Modifier.height(4.dp))
        Text(
            "Ein gemeinsames Fundament für Android, Desktop und Web.",
            style = MaterialTheme.typography.bodyLarge,
        )
    }
}

@Composable
private fun ConnectionCard() {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            Text("Geräteverbindung", style = MaterialTheme.typography.titleLarge)
            Text("USB, ADB und MCP sind noch nicht geprüft oder eingerichtet.")
        }
    }
}

@Composable
private fun FrameworkCard() {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            Text("Framework", style = MaterialTheme.typography.titleLarge)
            Text("Compose Multiplatform mit adaptivem Layout für schmale und breite Displays.")
            Text("Plattformstatus: Android, Desktop und Web sind als Ziele vorbereitet.")
        }
    }
}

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
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.remember
import androidx.compose.runtime.mutableStateOf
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
                        DepartmentsCard()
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
                            DepartmentsCard()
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

private data class DepartmentSummary(
    val name: String,
    val leader: String,
    val bestPractices: List<String>,
    val contextProtocol: String,
)

private val departments = listOf(
    DepartmentSummary("Executive Leadership", "Sky-EXE Leader", listOf("Vision & Strategy Alignment", "Stakeholder Communication", "Performance Oversight", "Resource Allocation", "Risk Management"), "Executive-Leadership Context Protocol"),
    DepartmentSummary("Account Management", "Sky-ACC Leader", listOf("Client Onboarding Process", "Regular Status Meetings", "Scope Creep Prevention", "Satisfaction Surveys", "Upsell Opportunities"), "Account-Management Context Protocol"),
    DepartmentSummary("Strategy & Planning", "Sky-STR Leader", listOf("Market Research Protocols", "Competitor Analysis", "SWOT Frameworks", "Roadmap Development", "Scenario Planning"), "Strategy-&-Planning Context Protocol"),
    DepartmentSummary("Creative Department", "Sky-CRE Leader", listOf("Creative Brief Standards", "Moodboard Process", "Feedback Loops", "Version Control", "Brand Guideline Compliance"), "Creative-Department Context Protocol"),
    DepartmentSummary("Content Marketing", "Sky-CON Leader", listOf("Content Calendar Template", "Persona-Based Planning", "Repurposing Strategy", "Performance Thresholds", "Topic Cluster Model"), "Content-Marketing Context Protocol"),
    DepartmentSummary("SEO", "Sky-SEO Leader", listOf("Technical Audit Checklist", "Keyword Research Process", "On-Page Optimization", "Link Building Strategy", "Core Web Vitals Monitoring"), "SEO Context Protocol"),
    DepartmentSummary("Paid Media/PPC", "Sky-PAI Leader", listOf("Campaign Structure Standards", "Budget Pacing Rules", "A/B Testing Protocols", "Negative Keyword Management", "ROAS Targets"), "Paid-Media/PPC Context Protocol"),
    DepartmentSummary("Social Media Management", "Sky-SOC Leader", listOf("Posting Cadence", "Engagement Response Times", "Content Mix Ratios", "Hashtag Strategy", "UGC Guidelines"), "Social-Media-Management Context Protocol"),
    DepartmentSummary("Email Marketing", "Sky-EMA Leader", listOf("List Segmentation Rules", "Deliverability Best Practices", "Automation Sequences", "A/B Test Framework", "Compliance Checks"), "Email-Marketing Context Protocol"),
    DepartmentSummary("Analytics/BI", "Sky-ANA Leader", listOf("Dashboard Standards", "KPI Definitions", "Data Quality Gates", "Anomaly Detection", "Predictive Modeling (CIP)"), "Analytics/BI Context Protocol"),
    DepartmentSummary("Development", "Sky-DEV Leader", listOf("Code Review Process", "Testing Protocols", "Deployment Checklist", "Security Audits", "Documentation Standards"), "Development Context Protocol"),
    DepartmentSummary("Operations/Admin", "Sky-OPE Leader", listOf("Invoice Process", "Contract Templates", "HR Onboarding", "Vendor Management", "Compliance Monitoring"), "Operations/Admin Context Protocol"),
    DepartmentSummary("Media Buying", "Sky-MED Leader", listOf("RFPs Process", "Negotiation Guidelines", "Performance Guarantees", "Makegood Policies", "Budget Tracking"), "Media-Buying Context Protocol"),
    DepartmentSummary("Community Management", "Sky-COM Leader", listOf("Moderation Guidelines", "Engagement Escalation", "Member Journey Mapping", "Event Planning", "Feedback Loops"), "Community-Management Context Protocol"),
    DepartmentSummary("Project Management", "Sky-PRO Leader", listOf("Scoping Template", "Timeline Standards", "Risk Register", "Change Order Process", "Post-Mortem Reviews"), "Project-Management Context Protocol"),
)

@Composable
private fun DepartmentsCard() {
    val query = remember { mutableStateOf("") }
    val selected = remember { mutableStateOf(departments.first()) }
    val visibleDepartments = departments.filter { it.name.contains(query.value, ignoreCase = true) }
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            Text("Agency Departments", style = MaterialTheme.typography.titleLarge)
            Text("15 Teams · MCP Context Protocol · CIP Integration")
            OutlinedTextField(
                value = query.value,
                onValueChange = { query.value = it },
                modifier = Modifier.fillMaxWidth(),
                label = { Text("Department suchen") },
                singleLine = true,
            )
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Column(modifier = Modifier.weight(1f)) {
                    visibleDepartments.forEach { department ->
                        TextButton(onClick = { selected.value = department }) {
                            Text("${department.name} · ${department.leader}")
                        }
                    }
                }
                Column(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text(selected.value.name, style = MaterialTheme.typography.titleMedium)
                    Text(selected.value.leader, style = MaterialTheme.typography.bodyMedium)
                    Text("Best Practices", style = MaterialTheme.typography.titleSmall)
                    selected.value.bestPractices.forEach { Text("• $it") }
                    Text("MCP + CIP", style = MaterialTheme.typography.titleSmall)
                    Text(selected.value.contextProtocol + " + CIP Integration")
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

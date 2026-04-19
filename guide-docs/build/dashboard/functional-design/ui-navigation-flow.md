# UI Navigation Flow - Unit 3 Dashboard

Design for the Streamlit multi-page navigation for the FraudShield Analyst Dashboard.

## Page Hierarchy

### 1. Home (Project Hub) - app.py
- **Purpose**: Welcome screen and system status.
- **Glassmorphism Design**: Interactive metrics and connection health.

### 2. Triage Hub (Transaction Monitor) - 1_Triage.py
- **Purpose**: Real-time monitoring and AI explanation.
- **Visuals**: Color-coded dataframe with risk-band indicators.

### 3. Insights (Analytics) - 2_Analytics.py
- **Purpose**: Deep-dive reporting with **Plotly Engine**.
- **Visuals**: Risk Gauges, Trend Areas, Categories Tree-maps.

### 4. Strategy (Settings) - 3_Settings.py
- **Purpose**: Fraud rule configuration.
- **Visuals**: Interactive sliders and rule toggles.

### 5. Orchestration (Control) - 4_Orchestrator.py
- **Purpose**: Triggering simulations and analysis.
- **Visuals**: Progress bars and status logs.

# Components

## Architecture Overview

```mermaid
C4Component
    title FraudShield - Component Diagram

    Container_Boundary(frontend, "Streamlit Frontend") {
        Component(pg_dash, "Dashboard Page", "Streamlit", "Color-coded transaction triage table with risk filters")
        Component(pg_analytics, "Analytics Page", "Streamlit", "Fraud trend charts, category breakdown, top flagged merchants")
        Component(pg_config, "Configuration Page", "Streamlit", "Rule threshold editor with persistence controls")
        Component(pg_generate, "Data Generation Page", "Streamlit", "Trigger synthetic dataset creation")
    }

    Container_Boundary(backend, "FastAPI Backend") {
        Component(api_layer, "API Router Layer", "FastAPI", "RESTful route handlers for /api/transactions, /api/rules, /api/analytics")
        Component(data_gen, "Synthetic Data Generator", "Python", "Generates 1,000 INR-localized transactions with fraud patterns")
        Component(rule_engine, "Rule-Based Fraud Engine", "Python", "Evaluates transactions against configurable fraud rules")
        Component(risk_scorer, "Weighted Risk Scorer", "Python", "Calculates composite 0-100 risk score using weighted average")
        Component(ai_analyzer, "Gemini AI Analyzer", "Python", "Sends flagged transactions to Gemini API with 3-retry resilience")
        Component(db_layer, "Database Access Layer", "Python/SQLite", "CRUD operations for transactions, rules, and analytics")
    }

    Container_Boundary(storage, "Data Layer") {
        ComponentDb(sqlite, "SQLite Database", "SQLite3", "Transactions, rule configs, analysis results")
    }

    Rel(pg_dash, api_layer, "HTTP GET/POST", "JSON")
    Rel(pg_analytics, api_layer, "HTTP GET", "JSON")
    Rel(pg_config, api_layer, "HTTP GET/PUT", "JSON")
    Rel(pg_generate, api_layer, "HTTP POST", "JSON")
    Rel(api_layer, data_gen, "Invokes")
    Rel(api_layer, rule_engine, "Invokes")
    Rel(api_layer, risk_scorer, "Invokes")
    Rel(api_layer, ai_analyzer, "Invokes")
    Rel(api_layer, db_layer, "Reads/Writes")
    Rel(data_gen, db_layer, "Writes")
    Rel(rule_engine, db_layer, "Reads rules config")
    Rel(ai_analyzer, db_layer, "Writes AI insights")
    Rel(db_layer, sqlite, "SQL")
```

---

## Component Definitions

### 1. Streamlit Frontend (Multi-Page App)

| Component | Responsibility |
|---|---|
| **Dashboard Page** | Displays color-coded transaction table. Filters by risk band. Shows alert detail panel with AI explanations. |
| **Analytics Page** | Renders fraud trend charts, risk distribution histograms, category breakdowns, top flagged merchants. |
| **Configuration Page** | Provides UI for editing rule thresholds (high-value amount, velocity window, etc.) stored in SQLite. |
| **Data Generation Page** | Provides a "Generate Data" button to trigger synthetic transaction creation. Shows generation status. |

### 2. FastAPI Backend

| Component | Responsibility |
|---|---|
| **API Router Layer** | Exposes RESTful endpoints (`/api/transactions`, `/api/rules`, `/api/analytics`, `/api/generate`). Routes requests to appropriate service components. |
| **Synthetic Data Generator** | Creates 1,000 INR-localized transactions mixing normal and suspicious patterns (unusual hours, high-value, velocity, geo anomaly, merchant mismatch). |
| **Rule-Based Fraud Engine** | Evaluates each transaction against 5 configurable rules. Produces individual rule signals (binary hit/miss per rule). |
| **Weighted Risk Scorer** | Accepts rule signals and computes a weighted average score (0–100). Each rule has a configurable weight. |
| **Gemini AI Analyzer** | Sends high-risk transactions to Gemini API for natural-language pattern explanation. Implements 3-retry with graceful fallback. |
| **Database Access Layer** | Abstracts all SQLite operations. Handles CRUD for transactions, rule configurations, and AI analysis results. |

### 3. Data Layer

| Component | Responsibility |
|---|---|
| **SQLite Database** | Stores transaction records, rule threshold configurations, weighted rule settings, and Gemini AI analysis results. |

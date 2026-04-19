# Units of Work

## Decomposition Strategy
FraudShield is a **single-service monolith** decomposed into **3 logical modules**. Each unit represents a development milestone built bottom-up: core logic first, API layer second, UI last.

## Unit Definitions

```mermaid
flowchart TD
    classDef unit1 fill:#1E88E5,stroke:#0D47A1,stroke-width:2px,color:#fff
    classDef unit2 fill:#43A047,stroke:#1B5E20,stroke-width:2px,color:#fff
    classDef unit3 fill:#FF7043,stroke:#BF360C,stroke-width:2px,color:#fff

    subgraph U1 ["Unit 1: Core Engine (Build First)"]
        DAL["Database Access Layer"]:::unit1
        DG["Synthetic Data Generator"]:::unit1
        RE["Rule-Based Fraud Engine"]:::unit1
        RS["Weighted Risk Scorer"]:::unit1
        AI["Gemini AI Analyzer"]:::unit1
        DB[("SQLite Schema")]:::unit1
    end

    subgraph U2 ["Unit 2: API Gateway (Build Second)"]
        API["FastAPI Router Layer"]:::unit2
        EP1["/api/transactions"]:::unit2
        EP2["/api/rules"]:::unit2
        EP3["/api/analytics"]:::unit2
    end

    subgraph U3 ["Unit 3: Dashboard UI (Build Third)"]
        PG1["Dashboard Page"]:::unit3
        PG2["Analytics Page"]:::unit3
        PG3["Configuration Page"]:::unit3
        PG4["Data Generation Page"]:::unit3
    end

    U1 -.->|"Exposes Python interfaces"| U2
    U2 -.->|"Exposes REST endpoints"| U3
```

---

### Unit 1: Core Engine
- **Purpose**: All business logic, data access, and external integrations
- **Components**: Database Access Layer, Synthetic Data Generator, Rule-Based Fraud Engine, Weighted Risk Scorer, Gemini AI Analyzer, SQLite Schema
- **Responsibilities**:
  - Define and initialize SQLite schema (transactions, rule configs, analysis results)
  - Generate 1,000 INR-localized synthetic transactions
  - Evaluate transactions against 5 configurable fraud rules
  - Compute weighted average risk scores (0–100)
  - Send high-risk flagged items to Gemini API with 3-retry resilience
  - Provide Python module interfaces consumed by Unit 2
- **Testing**: Unit tests with `pytest`, mock Gemini API calls

### Unit 2: API Gateway
- **Purpose**: RESTful HTTP interface bridging Core Engine to Dashboard
- **Components**: FastAPI Router Layer with 6 endpoints
- **Responsibilities**:
  - Expose `GET /api/transactions`, `POST /api/transactions/generate`, `POST /api/transactions/analyze`
  - Expose `GET /api/rules`, `PUT /api/rules/{rule_id}`
  - Expose `GET /api/analytics/summary`
  - Request validation, error handling, JSON serialization
  - Orchestrate calls to Unit 1 core modules
- **Testing**: Integration tests with FastAPI TestClient

### Unit 3: Dashboard UI
- **Purpose**: Streamlit multi-page application for analyst interaction
- **Components**: Dashboard Page, Analytics Page, Configuration Page, Data Generation Page
- **Responsibilities**:
  - Render color-coded transaction triage table with risk filters
  - Display fraud trend charts, risk distribution, category breakdowns, top flagged merchants
  - Provide rule threshold editing interface
  - Provide "Generate Data" trigger with status feedback
  - HTTP calls to Unit 2 API endpoints
- **Testing**: Manual UI verification, Streamlit component tests

---

## Code Organization Strategy

```
FraudShield/
├── app/                          # Unit 1: Core Engine
│   ├── __init__.py
│   ├── models.py                 # Pydantic models (Transaction, RuleConfig, etc.)
│   ├── database.py               # DatabaseAccessLayer + SQLite schema init
│   ├── generator.py              # SyntheticDataGenerator
│   ├── engine.py                 # RuleBasedFraudEngine
│   ├── scorer.py                 # WeightedRiskScorer
│   └── analyzer.py               # GeminiAIAnalyzer (with retry)
├── api/                          # Unit 2: API Gateway
│   ├── __init__.py
│   ├── main.py                   # FastAPI app instance + CORS
│   ├── routes_transactions.py    # /api/transactions endpoints
│   ├── routes_rules.py           # /api/rules endpoints
│   └── routes_analytics.py       # /api/analytics endpoints
├── dashboard/                    # Unit 3: Dashboard UI
│   ├── Home.py                   # Streamlit app entry point
│   └── pages/
│       ├── 1_Dashboard.py        # Transaction triage table
│       ├── 2_Analytics.py        # Fraud trend charts
│       ├── 3_Configuration.py    # Rule threshold editor
│       └── 4_Generate_Data.py    # Synthetic data trigger
├── tests/                        # Tests for all units
│   ├── test_database.py
│   ├── test_generator.py
│   ├── test_engine.py
│   ├── test_scorer.py
│   ├── test_analyzer.py
│   ├── test_api.py
│   └── conftest.py
├── requirements.txt
├── .env                          # Gemini API key
└── README.md
```

## Development Order
1. **Unit 1** → Core Engine (all backend logic, data layer, AI integration)
2. **Unit 2** → API Gateway (FastAPI routes consuming Unit 1)
3. **Unit 3** → Dashboard UI (Streamlit pages consuming Unit 2)

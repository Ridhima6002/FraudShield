# Services

## Service Orchestration Overview

```mermaid
sequenceDiagram
    participant ST as Streamlit Frontend
    participant API as FastAPI Router
    participant DG as Data Generator
    participant RE as Rule Engine
    participant RS as Risk Scorer
    participant AI as Gemini Analyzer
    participant DB as SQLite Database

    Note over ST, DB: Flow 1: Synthetic Data Generation
    ST->>+API: POST /api/transactions/generate
    API->>+DG: generate_transactions(1000)
    DG->>DB: save_transactions(txns)
    DG-->>-API: GenerationResult
    API-->>-ST: 201 Created

    Note over ST, DB: Flow 2: Fraud Analysis Pipeline
    ST->>+API: POST /api/transactions/analyze
    API->>DB: get unscored transactions
    loop For each transaction
        API->>+RE: evaluate_transaction(txn, rules)
        RE->>DB: get_rule_configs()
        RE-->>-API: RuleResult
        API->>+RS: calculate_score(rule_result, weights)
        RS-->>-API: risk_score (0-100)
        alt risk_score > threshold
            API->>+AI: analyze_transaction(txn, rule_result)
            AI->>AI: _retry_with_backoff(3x)
            AI->>DB: save_analysis_result()
            AI-->>-API: AIInsight
        end
    end
    API->>DB: update transaction scores
    API-->>-ST: AnalysisResult

    Note over ST, DB: Flow 3: Dashboard Data Fetch
    ST->>+API: GET /api/transactions?risk_band=high
    API->>DB: get_transactions(filters)
    API-->>-ST: list[Transaction]

    Note over ST, DB: Flow 4: Rule Configuration Update
    ST->>+API: PUT /api/rules/{rule_id}
    API->>DB: update_rule_config()
    API-->>-ST: 200 OK
```

---

## Service Definitions

### 1. Data Generation Service
- **Trigger**: `POST /api/transactions/generate`
- **Orchestration**: API Router → SyntheticDataGenerator → DatabaseAccessLayer
- **Responsibility**: Coordinates creation of 1,000 INR-localized transactions and persists them to SQLite.

### 2. Fraud Analysis Service
- **Trigger**: `POST /api/transactions/analyze`
- **Orchestration**: API Router → RuleBasedFraudEngine → WeightedRiskScorer → (conditionally) GeminiAIAnalyzer → DatabaseAccessLayer
- **Responsibility**: Runs the full fraud detection pipeline. Evaluates rules, computes weighted scores, and optionally escalates high-risk items to Gemini AI. This is the core business-critical service.

### 3. Transaction Query Service
- **Trigger**: `GET /api/transactions`
- **Orchestration**: API Router → DatabaseAccessLayer
- **Responsibility**: Retrieves filtered transaction records for the Streamlit dashboard table.

### 4. Rule Configuration Service
- **Trigger**: `GET /api/rules`, `PUT /api/rules/{rule_id}`
- **Orchestration**: API Router → DatabaseAccessLayer
- **Responsibility**: Reads and updates rule threshold configurations. Changes take effect immediately on the next analysis run.

### 5. Analytics Service
- **Trigger**: `GET /api/analytics/summary`
- **Orchestration**: API Router → DatabaseAccessLayer (aggregate queries)
- **Responsibility**: Computes and returns aggregated fraud metrics (trends over time, category breakdowns, risk distribution, top flagged merchants) for the Analytics page.

# Code Summary — Unit 1: Core Engine

This document represents the completed source code components for Unit 1: Core Engine.

## Component Inventory

### 1. Project Foundation
- **`core/__init__.py`**: Application package initialization.
- **`tests/conftest.py`**: Pytest fixtures providing isolated SQLite instances.
- **`requirements.txt`**: Dependency manifest (FastAPI, Streamlit, Gemini, etc.).

### 2. Domain Models (`core/models.py`)
- **`Transaction`**: Core entity with `format_inr()` logic.
- **`UserProfile`**: Account behavior profile with usual cities and merchant categories.
- **`RuleConfig` & `RuleResult`**: Rule thresholds and execution outcomes.
- **`AIAnalysis`**: Persistence format for Gemini insights.

### 3. Database Access Layer (`core/database.py`)
- **`DatabaseAccessLayer`**: SQLite wrapper initializing 5 tables.
- **Key Methods**: `save_transactions`, `get_transactions`, `get_rule_configs`, `update_rule_config`, `save_analysis_result`, `get_analytics_summary`.
- **Seeding**: Populates 5 default rules on fresh initialization.

### 4. Synthetic Data Generator (`core/generator.py`)
- **`SyntheticDataGenerator`**: Produces 1,000 INR transactions with an 80/20 normal-to-suspicious ratio.
- **Patterns Injected**: `high_value`, `unusual_hours`, `velocity`, `geo_anomaly`, `merchant_mismatch`.

### 5. Rule-Based Fraud Engine (`core/engine.py`)
- **`RuleBasedFraudEngine`**: Orchestrates 5 checks against individual transactions based on hot-reloadable thresholds (`RuleConfig`).

### 6. Weighted Risk Scorer (`core/scorer.py`)
- **`WeightedRiskScorer`**: Applies `risk_score = Σ(rule_score_i × weight_i)` logic.
- **Risk Bands**: Low (0-30), Medium (31-60), High (61-80), Critical (81-100).

### 7. Gemini AI Analyzer (`core/ai_client.py`)
- **`GeminiAIAnalyzer`**: Formats contextual prompts for Gemini 3.1 Pro.
- **Resilience**: Implements 3-retry blocks with exponential backoff and graceful degradation.

### 8. Analytics Engine (`core/analytics.py`)
- **`AnalyticsEngine`**: Aggregates metric views, including fraud rates, category distribution, risk bands, and heavily flagged merchants.

### 9. Internal HTTP Server (`core/server.py`)
- **`core/server.py`**: FastAPI entry point exposing Core Engine functionality.
- **Key Routes**:
  - `POST /api/transactions/generate`
  - `POST /api/transactions/analyze`
  - `GET /api/transactions`
  - `GET /api/rules`
  - `PUT /api/rules/{rule_id}`
  - `GET /api/analytics/summary`

---

## Story Traceability

| Story Outline | Covered By Components | Status |
|---|---|---|
| **Story 1: Data Generation** | `generator.py`, `database.py`, `server.py` | ✅ Complete |
| **Story 2: Rule Configuration** | `database.py`, `server.py` | ✅ Complete |
| **Story 3: Weighted Risk Scoring** | `engine.py`, `scorer.py`, `server.py`| ✅ Complete |
| **Story 4: AI Explanation** | `ai_client.py`, `database.py`, `server.py` | ✅ Complete |
| **Story 5: Resilient AI** | `ai_client.py` (Retry Logic) | ✅ Complete |
| **Story 7: Risk Trends** | `analytics.py`, `server.py` | ✅ Complete |

*Unit 1 components currently hold zero external dependencies, functioning as the foundational spine of FraudShield.*

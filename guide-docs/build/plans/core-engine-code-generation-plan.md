# Code Generation Plan — Unit 1: Core Engine

## Unit Context
- **Unit**: Core Engine
- **Stories**: Story 1 (Generate Data), Story 2 (Configure Rules), Story 3 (Weighted Risk Score), Story 4 (AI Explanation), Story 5 (Resilient AI), Story 7 (Risk Trends)
- **Dependencies**: None (foundational unit)
- **Interfaces Exposed**: Python modules + FastAPI REST endpoints consumed by Unit 3 (Dashboard UI)
- **Database Entities**: Transaction, UserProfile, RuleConfig, RuleResult, AIAnalysis

## Code Location
- **Application Code**: `c:\Users\Ridhima\OneDrive\Desktop\Courses\DeployAI\Workshop\SPIT\FraudShield\app\`
- **Tests**: `c:\Users\Ridhima\OneDrive\Desktop\Courses\DeployAI\Workshop\SPIT\FraudShield\tests\`
- **Documentation**: `guide-docs/build/core-engine/code/`

## Generation Steps

### Step 1: Project Structure & Dependencies
- [x] Create `app/` package with `__init__.py`
- [x] Create `tests/` package with `conftest.py`
- [x] Create `requirements.txt` (fastapi, uvicorn, streamlit, google-generativeai, pydantic, pytest, requests, python-dotenv)
- [x] Create `.env.example` for Gemini API key

### Step 2: Data Models (`app/models.py`)
- [x] Pydantic models: Transaction, UserProfile, RuleConfig, RuleResult, AIAnalysis
- [x] Enums: RiskBand (Low/Medium/High/Critical), AnalysisStatus
- [x] INR localization helper

### Step 3: Database Manager (`app/database.py`) + Tests
- [x] DatabaseAccessLayer class with SQLite schema init (5 tables)
- [x] CRUD: save_transactions, get_transactions, get_rule_configs, update_rule_config, save_analysis_result
- [x] Seed default rule configs on first init
- [x] `tests/test_database.py` — schema, CRUD, seeding, filters

### Step 4: Synthetic Data Generator (`app/generator.py`) + Tests
- [x] SyntheticDataGenerator class — 1,000 INR transactions (80/20 split)
- [x] 50 user profiles, Indian names/cities/merchants
- [x] ₹ formatting with Indian comma grouping
- [x] `tests/test_generator.py` — count, ratio, formatting, profiles

### Step 5: Rule Engine (`app/engine.py`) + Tests
- [x] RuleBasedFraudEngine with 5 checks: high_value, unusual_hours, velocity, geo_anomaly, merchant_mismatch
- [x] evaluate_transaction() orchestrator loading thresholds from RuleConfig
- [x] `tests/test_engine.py` — each rule independently, clean txns, disabled rules

### Step 6: Risk Scorer (`app/scorer.py`) + Tests
- [x] WeightedRiskScorer — `risk_score = Σ(rule_score_i × weight_i)`
- [x] Risk bands: Low (0-30), Medium (31-60), High (61-80), Critical (81-100)
- [x] `tests/test_scorer.py` — zero/all triggers, tiered weights, band boundaries

### Step 7: AI Integration Client (`app/analyzer.py`) + Tests
- [x] GeminiAIAnalyzer — Gemini 3.1 Pro via Google Generative AI SDK
- [x] Structured prompt with transaction context + triggered rules
- [x] 3-retry with exponential backoff, graceful fallback
- [x] `tests/test_analyzer.py` — prompt construction, mocked API, retry logic, fallback

### Step 8: Analytics Engine (`app/analytics.py`) + Tests
- [x] AnalyticsEngine — fraud_rate_trend, category_breakdown, risk_distribution, top_flagged_merchants, summary_stats
- [x] `tests/test_analytics.py` — aggregation accuracy, ranking, bucket counts

### Step 9: Internal HTTP Server (`app/server.py`) + Tests
- [x] FastAPI app with CORS middleware
- [x] Routes: GET/POST /api/transactions, GET/PUT /api/rules, GET /api/analytics/summary
- [x] Wire to all core modules, request validation, error handling
- [x] `tests/test_server.py` — all endpoints, validation, error responses, e2e flow

### Step 10: Code Summary Documentation
- [x] Generate `guide-docs/build/core-engine/code/code-summary.md`
- [x] Document all modules, classes, and public interfaces
- [x] Include story traceability matrix

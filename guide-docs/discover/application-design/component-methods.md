# Component Methods

## Method Signatures Overview

```mermaid
classDiagram
    class SyntheticDataGenerator {
        +generate_transactions(count: int) list~Transaction~
        -_create_normal_transaction() Transaction
        -_create_suspicious_transaction(pattern: str) Transaction
        -_localize_amount(amount: float) str
    }

    class RuleBasedFraudEngine {
        +evaluate_transaction(txn: Transaction, rules: list~RuleConfig~) RuleResult
        +check_high_value(txn: Transaction, threshold: float) bool
        +check_unusual_hours(txn: Transaction, start: int, end: int) bool
        +check_velocity(txn: Transaction, window_mins: int, max_count: int) bool
        +check_geo_anomaly(txn: Transaction, history: list~str~) bool
        +check_merchant_mismatch(txn: Transaction, profile: UserProfile) bool
    }

    class WeightedRiskScorer {
        +calculate_score(rule_results: RuleResult, weights: dict) float
        +normalize_score(raw: float) int
    }

    class GeminiAIAnalyzer {
        +analyze_transaction(txn: Transaction, rule_result: RuleResult) AIInsight
        -_build_prompt(txn: Transaction, rule_result: RuleResult) str
        -_call_gemini_api(prompt: str) str
        -_retry_with_backoff(func: Callable, max_retries: int) Any
    }

    class DatabaseAccessLayer {
        +save_transactions(txns: list~Transaction~) None
        +get_transactions(filters: dict) list~Transaction~
        +get_rule_configs() list~RuleConfig~
        +update_rule_config(rule_id: str, config: RuleConfig) None
        +save_analysis_result(txn_id: str, insight: AIInsight) None
        +get_analytics_summary() AnalyticsSummary
    }

    class APIRouterLayer {
        +GET /api/transactions(filters) list~Transaction~
        +POST /api/transactions/generate(count) GenerationResult
        +POST /api/transactions/analyze() AnalysisResult
        +GET /api/rules() list~RuleConfig~
        +PUT /api/rules/rule_id(config) RuleConfig
        +GET /api/analytics/summary() AnalyticsSummary
    }

    APIRouterLayer --> SyntheticDataGenerator
    APIRouterLayer --> RuleBasedFraudEngine
    APIRouterLayer --> WeightedRiskScorer
    APIRouterLayer --> GeminiAIAnalyzer
    APIRouterLayer --> DatabaseAccessLayer
    RuleBasedFraudEngine --> DatabaseAccessLayer
    GeminiAIAnalyzer --> DatabaseAccessLayer
    SyntheticDataGenerator --> DatabaseAccessLayer
    WeightedRiskScorer ..> RuleBasedFraudEngine : consumes RuleResult
```

---

## Detailed Method Signatures

### SyntheticDataGenerator

| Method | Input | Output | Purpose |
|---|---|---|---|
| `generate_transactions(count)` | `count: int` | `list[Transaction]` | Orchestrates generation of `count` localized INR transactions |
| `_create_normal_transaction()` | — | `Transaction` | Generates a single benign transaction record |
| `_create_suspicious_transaction(pattern)` | `pattern: str` | `Transaction` | Generates a transaction matching a specific fraud pattern |
| `_localize_amount(amount)` | `amount: float` | `str` | Formats amount with ₹ symbol and Indian comma grouping |

### RuleBasedFraudEngine

| Method | Input | Output | Purpose |
|---|---|---|---|
| `evaluate_transaction(txn, rules)` | `Transaction, list[RuleConfig]` | `RuleResult` | Runs all rule checks against a transaction |
| `check_high_value(txn, threshold)` | `Transaction, float` | `bool` | Returns True if amount exceeds threshold |
| `check_unusual_hours(txn, start, end)` | `Transaction, int, int` | `bool` | Returns True if transaction hour falls in suspicious window |
| `check_velocity(txn, window_mins, max_count)` | `Transaction, int, int` | `bool` | Returns True if user has too many transactions in window |
| `check_geo_anomaly(txn, history)` | `Transaction, list[str]` | `bool` | Returns True if city is new relative to user history |
| `check_merchant_mismatch(txn, profile)` | `Transaction, UserProfile` | `bool` | Returns True if merchant category deviates from user profile |

### WeightedRiskScorer

| Method | Input | Output | Purpose |
|---|---|---|---|
| `calculate_score(rule_results, weights)` | `RuleResult, dict` | `float` | Computes weighted average from rule signals and configured weights |
| `normalize_score(raw)` | `float` | `int` | Clamps and rounds score to 0–100 integer range |

### GeminiAIAnalyzer

| Method | Input | Output | Purpose |
|---|---|---|---|
| `analyze_transaction(txn, rule_result)` | `Transaction, RuleResult` | `AIInsight` | Full pipeline: prompt → API call → parse response |
| `_build_prompt(txn, rule_result)` | `Transaction, RuleResult` | `str` | Constructs contextual Gemini prompt with transaction + rule data |
| `_call_gemini_api(prompt)` | `str` | `str` | Raw Gemini API invocation |
| `_retry_with_backoff(func, max_retries)` | `Callable, int` | `Any` | Generic 3-retry wrapper with exponential backoff |

### DatabaseAccessLayer

| Method | Input | Output | Purpose |
|---|---|---|---|
| `save_transactions(txns)` | `list[Transaction]` | `None` | Bulk-inserts transactions into SQLite |
| `get_transactions(filters)` | `dict` | `list[Transaction]` | Queries transactions with optional filters |
| `get_rule_configs()` | — | `list[RuleConfig]` | Reads all rule threshold configurations |
| `update_rule_config(rule_id, config)` | `str, RuleConfig` | `None` | Updates a specific rule threshold |
| `save_analysis_result(txn_id, insight)` | `str, AIInsight` | `None` | Persists Gemini AI analysis output |
| `get_analytics_summary()` | — | `AnalyticsSummary` | Aggregates fraud metrics for dashboard charts |

### API Router Layer (FastAPI)

| Endpoint | Method | Input | Output | Purpose |
|---|---|---|---|---|
| `/api/transactions` | GET | `filters: query params` | `list[Transaction]` | Retrieve transactions with optional filtering |
| `/api/transactions/generate` | POST | `count: int` | `GenerationResult` | Trigger synthetic data generation |
| `/api/transactions/analyze` | POST | — | `AnalysisResult` | Run fraud engine + AI analysis on all unscored transactions |
| `/api/rules` | GET | — | `list[RuleConfig]` | Retrieve current rule configurations |
| `/api/rules/{rule_id}` | PUT | `RuleConfig` | `RuleConfig` | Update a specific rule threshold |
| `/api/analytics/summary` | GET | — | `AnalyticsSummary` | Get aggregated analytics data for charts |

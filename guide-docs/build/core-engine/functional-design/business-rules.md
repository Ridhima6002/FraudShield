# Business Rules — Unit 1: Core Engine

## Rule Index

```mermaid
flowchart LR
    classDef valid fill:#66BB6A,stroke:#2E7D32,stroke-width:2px,color:#fff
    classDef constraint fill:#FFA726,stroke:#E65100,stroke-width:2px,color:#fff
    classDef policy fill:#42A5F5,stroke:#1565C0,stroke-width:2px,color:#fff

    subgraph Validation ["Input Validation Rules"]
        V1["BR-V01: Amount > 0"]:::valid
        V2["BR-V02: Valid merchant category"]:::valid
        V3["BR-V03: Valid city name"]:::valid
        V4["BR-V04: Valid timestamp"]:::valid
    end

    subgraph Constraints ["Data Constraints"]
        C1["BR-C01: 1,000 txns per generation"]:::constraint
        C2["BR-C02: 80/20 normal/suspicious ratio"]:::constraint
        C3["BR-C03: Score range 0-100"]:::constraint
        C4["BR-C04: Max 3 API retries"]:::constraint
    end

    subgraph Policies ["Business Policies"]
        P1["BR-P01: Tiered weight distribution"]:::policy
        P2["BR-P02: AI threshold >= 70"]:::policy
        P3["BR-P03: INR localization always"]:::policy
        P4["BR-P04: Graceful AI degradation"]:::policy
    end
```

---

## Detailed Business Rules

### Validation Rules

| ID | Rule | Condition | Action on Violation |
|---|---|---|---|
| BR-V01 | Transaction amount must be positive | `amount > 0` | Reject transaction, log error |
| BR-V02 | Merchant category must be from known set | `category IN known_categories` | Default to "Other" |
| BR-V03 | City must be a valid Indian city | `city IN city_list` | Default to "Unknown" |
| BR-V04 | Timestamp must be valid datetime | `parseable and not future` | Reject transaction |

### Data Constraints

| ID | Rule | Constraint | Enforcement |
|---|---|---|---|
| BR-C01 | Each generation creates exactly 1,000 transactions | `len(generated) == count` | Generator loop control |
| BR-C02 | Suspicious ratio is 80% normal / 20% suspicious | `suspicious = int(count * 0.20)` | Generator split logic |
| BR-C03 | Risk score is always an integer 0–100 | `0 <= score <= 100` | `normalize_score()` clamps |
| BR-C04 | Gemini API retries capped at 3 | `retry_count <= 3` | Retry loop with counter |
| BR-C05 | All weights must sum to 1.0 | `sum(weights.values()) == 1.0` | Validation on config save |
| BR-C06 | Transaction ID is globally unique UUID | `uuid4()` | Generated at creation |

### Business Policies

| ID | Rule | Policy | Rationale |
|---|---|---|---|
| BR-P01 | Tiered weight distribution | high_value=0.30, velocity=0.25, geo=0.20, hours=0.15, merchant=0.10 | Weights reflect relative fraud severity |
| BR-P02 | AI analysis threshold | Only transactions with `risk_score >= 81` are sent to Gemini 3.1 Pro | Minimize API costs; focus AI on critical cases |
| BR-P03 | INR localization is mandatory | All amounts displayed as `₹X,XX,XXX` with Indian grouping | RBI compliance, user familiarity |
| BR-P04 | Graceful AI degradation | On Gemini failure after 3 retries, display rule-based score only with "AI Unavailable" | Dashboard must never crash due to external API |
| BR-P05 | Rule configs are hot-reloadable | Updated thresholds take effect on next analysis run, no restart needed | Operational flexibility |
| BR-P06 | All rule checks are independent | Each rule evaluates in isolation; no rule depends on another rule's result | Ensures INVEST compliance for stories |

### Scoring Formula Rules

| ID | Rule | Formula |
|---|---|---|
| BR-S01 | Weighted average calculation | `risk_score = Σ(rule_score_i × weight_i)` producing 0-100 |
| BR-S02 | Only enabled rules participate | `if rule.enabled == False: skip` |
| BR-S03 | Zero triggered rules = score 0 | `if no rules triggered: score = 0` |
| BR-S04 | All rules triggered = score 100 | `if all rules triggered: score = 100` |

### Error Handling Rules

| ID | Rule | Scenario | Handling |
|---|---|---|---|
| BR-E01 | Database connection failure | SQLite file locked or corrupt | Raise exception, return HTTP 500 |
| BR-E02 | Gemini API rate limit (429) | Too many requests | Retry with exponential backoff |
| BR-E03 | Gemini API server error (5xx) | API down | Retry with exponential backoff |
| BR-E04 | Gemini API invalid response | Unparseable response | Log warning, mark analysis "Failed" |
| BR-E05 | Invalid rule config update | Weight < 0 or > 1 | Reject with validation error |

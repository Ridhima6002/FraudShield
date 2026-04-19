# Business Logic Model — Unit 1: Core Engine

## Processing Pipeline

```mermaid
flowchart TD
    classDef gen fill:#42A5F5,stroke:#1565C0,stroke-width:2px,color:#fff
    classDef rule fill:#66BB6A,stroke:#2E7D32,stroke-width:2px,color:#fff
    classDef score fill:#FFA726,stroke:#E65100,stroke-width:2px,color:#fff
    classDef ai fill:#AB47BC,stroke:#6A1B9A,stroke-width:2px,color:#fff
    classDef db fill:#78909C,stroke:#37474F,stroke-width:2px,color:#fff
    classDef decision fill:#EF5350,stroke:#B71C1C,stroke-width:2px,color:#fff

    G1["Generate 1,000 Transactions"]:::gen
    G2["Create 50 UserProfiles"]:::gen
    G3["80% Normal + 20% Suspicious"]:::gen
    
    R1["Load RuleConfigs from DB"]:::rule
    R2["Evaluate 5 Rules per Transaction"]:::rule
    R3["Produce RuleResult per Rule"]:::rule
    
    S1["Collect RuleResults"]:::score
    S2["Apply Tiered Weights"]:::score
    S3["Compute Weighted Average"]:::score
    S4["Normalize to 0-100"]:::score
    S5["Assign Risk Band"]:::score
    
    D1{"Score >= 70?"}:::decision
    
    A1["Build Gemini Prompt"]:::ai
    A2["Call API with 3-Retry"]:::ai
    A3["Parse AI Explanation"]:::ai
    A4["Store AIAnalysis"]:::ai
    
    DB1[("SQLite")]:::db
    
    G1 --> G2 --> G3
    G3 -->|"Persist"| DB1
    
    DB1 -->|"Read batch"| R1
    R1 --> R2 --> R3
    R3 --> S1 --> S2 --> S3 --> S4 --> S5
    S5 -->|"Update score"| DB1
    S5 --> D1
    
    D1 -- "Yes" --> A1 --> A2 --> A3 --> A4
    A4 -->|"Persist"| DB1
    D1 -- "No" --> DB1
```

---

## Algorithm 1: Synthetic Data Generation

### Input
- `count`: int (default 1000)

### Process
1. Generate ~50 unique UserProfiles with Indian names, cities (Mumbai, Delhi, Bangalore, Chennai, Kolkata, Hyderabad, Pune, Ahmedabad, etc.), and merchant category preferences
2. For each transaction:
   - **80% Normal**: Random amount ₹100–₹50,000, regular hours (8AM–10PM), user's usual city, matching merchant category
   - **20% Suspicious**: Inject one or more fraud patterns:
     - **High-Value** (5%): Amount ₹1,00,000–₹10,00,000+
     - **Unusual Hours** (5%): Timestamp between 00:00–05:00
     - **Velocity** (4%): 3+ transactions within 10 minutes for same user
     - **Geo Anomaly** (3%): City not in user's historical list
     - **Merchant Mismatch** (3%): Category outside user's usual categories
3. Localize all amounts with ₹ symbol and Indian comma grouping (e.g., ₹1,50,000)
4. Persist all transactions + profiles to SQLite

### Output
- `list[Transaction]` (1,000 records)
- Side effect: UserProfiles and Transactions persisted to SQLite

---

## Algorithm 2: Rule Evaluation Pipeline

### Input
- `transaction: Transaction`
- `rules: list[RuleConfig]` (loaded from DB)

### Process
For each enabled rule, evaluate:

| Rule | Check | Default Threshold |
|---|---|---|
| `high_value` | `txn.amount > threshold` | ₹1,00,000 |
| `unusual_hours` | `txn.hour >= 0 AND txn.hour < 5` | 0:00–5:00 |
| `velocity` | `count(user_txns within window) > max_count` | 3 txns in 10 min |
| `geo_anomaly` | `txn.city NOT IN user.usual_cities` | N/A |
| `merchant_mismatch` | `txn.merchant_category NOT IN user.usual_categories` | N/A |

### Output
- `list[RuleResult]` — one per rule, each with `triggered: bool` and `details: str`

---

## Algorithm 3: Weighted Risk Scoring

### Input
- `rule_results: list[RuleResult]`
- `weights: dict` (from RuleConfig)

### Formula
```
risk_score = Σ (rule_score_i × weight_i)    producing 0-100
```
Where `rule_score_i` = 100 if rule triggered, 0 if not.

### Default Weights (Tiered)

| Rule | Weight | Rationale |
|---|---|---|
| `high_value` | 0.30 (30%) | Highest financial impact |
| `velocity` | 0.25 (25%) | Strong fraud indicator |
| `geo_anomaly` | 0.20 (20%) | Moderate signal |
| `unusual_hours` | 0.15 (15%) | Weaker standalone signal |
| `merchant_mismatch` | 0.10 (10%) | Weakest standalone signal |

### Risk Band Assignment

| Score Range | Band | Color Code |
|---|---|---|
| 0–30 | Low | 🟢 Green |
| 31–60 | Medium | 🟡 Yellow |
| 61–80 | High | 🟠 Orange |
| 81–100 | Critical | 🔴 Red |

### Output
- `risk_score: int` (0–100)
- `risk_band: str` (Low/Medium/High/Critical)

---

## Algorithm 4: Gemini AI Analysis

### Trigger Condition
- `transaction.risk_score >= 81` (Critical band only)

### Input
- `transaction: Transaction`
- `rule_results: list[RuleResult]` (which rules fired)

### Model
- **Gemini 3.1 Pro** via Google Generative AI SDK

### Structured Prompt Template
```
You are a fraud detection analyst at an Indian bank.

## Transaction Context
- Transaction ID: {id}
- Amount: {amount_display}
- Merchant: {merchant_name} ({merchant_category})
- City: {city}
- Time: {timestamp}
- Account Holder: {user_name}
- Usual Cities: {usual_cities}
- Usual Categories: {usual_categories}

## Triggered Rules
{for each triggered rule:}
- [{rule_name}]: {rule_details}
{end}

## Risk Score
- Weighted Score: {risk_score}/100
- Risk Band: {risk_band}

## Instructions
Based on the transaction context and triggered rules above, provide:
1. **Pattern Explanation**: Why does this transaction appear suspicious? Reference the specific triggered rules and transaction attributes.
2. **Risk Recommendation**: Should this transaction be investigated, blocked, or monitored? Provide reasoning.
Keep the response concise (under 200 words).
```

### Retry Logic
1. Attempt API call
2. On failure (network error, rate limit, 5xx): wait `2^attempt` seconds
3. Retry up to 3 times total
4. On final failure: set `status = "Failed"`, keep rule-based score with "AI Analysis Unavailable" label

### Output
- `AIAnalysis` entity with `pattern_explanation`, `recommendation`, `status`, `retry_count`

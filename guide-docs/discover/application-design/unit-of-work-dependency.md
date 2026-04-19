# Unit of Work Dependencies

## Dependency Matrix

```mermaid
flowchart LR
    classDef unit1 fill:#1E88E5,stroke:#0D47A1,stroke-width:2px,color:#fff
    classDef unit2 fill:#43A047,stroke:#1B5E20,stroke-width:2px,color:#fff
    classDef unit3 fill:#FF7043,stroke:#BF360C,stroke-width:2px,color:#fff
    classDef ext fill:#E53935,stroke:#B71C1C,stroke-width:2px,color:#fff

    U1["Unit 1: Core Engine"]:::unit1
    U2["Unit 2: API Gateway"]:::unit2
    U3["Unit 3: Dashboard UI"]:::unit3
    EXT["Gemini API (External)"]:::ext

    U2 -->|"Python import"| U1
    U3 -->|"HTTP/JSON"| U2
    U1 -->|"HTTPS + 3-Retry"| EXT
```

## Dependency Relationships

| From | To | Type | Interface | Notes |
|---|---|---|---|---|
| Unit 2 (API Gateway) | Unit 1 (Core Engine) | Direct Import | Python modules | API routes import and call core engine functions |
| Unit 3 (Dashboard UI) | Unit 2 (API Gateway) | Network | HTTP/JSON REST | Streamlit calls FastAPI endpoints via `requests` |
| Unit 1 (Core Engine) | Gemini API | Network | HTTPS | External API with 3-retry exponential backoff |
| Unit 1 (Core Engine) | SQLite | I/O | SQL/File | Local filesystem database |

## Build Order Rationale

```mermaid
gantt
    title FraudShield Development Sequence
    dateFormat X
    axisFormat %s

    section Unit 1 - Core Engine
    Database + Models           :u1a, 0, 1
    Data Generator              :u1b, after u1a, 1
    Rule Engine + Scorer        :u1c, after u1b, 1
    AI Analyzer                 :u1d, after u1c, 1
    Unit Tests                  :u1e, after u1d, 1

    section Unit 2 - API Gateway
    FastAPI Setup + Routes      :u2a, after u1e, 1
    Integration Tests           :u2b, after u2a, 1

    section Unit 3 - Dashboard
    Streamlit Pages             :u3a, after u2b, 1
    UI Verification             :u3b, after u3a, 1
```

## Key Constraints
- **Unit 2 cannot start** until Unit 1 Python interfaces are stable
- **Unit 3 cannot start** until Unit 2 REST endpoints are functional
- **Unit 1 is self-contained** apart from the external Gemini API dependency

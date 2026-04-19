# Component Dependencies

## Dependency Matrix

```mermaid
flowchart LR
    classDef frontend fill:#1E88E5,stroke:#0D47A1,stroke-width:2px,color:#fff
    classDef backend fill:#43A047,stroke:#1B5E20,stroke-width:2px,color:#fff
    classDef data fill:#FFB300,stroke:#FF6F00,stroke-width:2px,color:#fff
    classDef external fill:#E53935,stroke:#B71C1C,stroke-width:2px,color:#fff

    subgraph Frontend ["Streamlit Frontend"]
        P1["Dashboard Page"]:::frontend
        P2["Analytics Page"]:::frontend
        P3["Configuration Page"]:::frontend
        P4["Data Generation Page"]:::frontend
    end

    subgraph Backend ["FastAPI Backend"]
        API["API Router"]:::backend
        DG["Data Generator"]:::backend
        RE["Rule Engine"]:::backend
        RS["Risk Scorer"]:::backend
        AI["AI Analyzer"]:::backend
        DAL["DB Access Layer"]:::backend
    end

    subgraph Data ["Storage"]
        DB[("SQLite")]:::data
    end

    subgraph External ["External"]
        GEM["Gemini API"]:::external
    end

    P1 -->|HTTP| API
    P2 -->|HTTP| API
    P3 -->|HTTP| API
    P4 -->|HTTP| API

    API --> DG
    API --> RE
    API --> RS
    API --> AI
    API --> DAL

    DG --> DAL
    RE --> DAL
    AI --> DAL
    AI -->|HTTPS + 3-Retry| GEM
    RS -.->|Consumes| RE

    DAL --> DB
```

---

## Dependency Relationships

| From | To | Type | Protocol | Notes |
|---|---|---|---|---|
| All Streamlit Pages | API Router | Runtime | HTTP/JSON | Frontend calls backend REST endpoints |
| API Router | Data Generator | Direct Call | Python | Invoked on POST /api/transactions/generate |
| API Router | Rule Engine | Direct Call | Python | Invoked during analysis pipeline |
| API Router | Risk Scorer | Direct Call | Python | Invoked after rule evaluation |
| API Router | AI Analyzer | Direct Call | Python | Conditionally invoked for high-risk transactions |
| API Router | DB Access Layer | Direct Call | Python | All data persistence and queries |
| Data Generator | DB Access Layer | Direct Call | Python | Persists generated transactions |
| Rule Engine | DB Access Layer | Direct Call | Python | Reads rule threshold configurations |
| AI Analyzer | DB Access Layer | Direct Call | Python | Persists AI analysis results |
| AI Analyzer | Gemini API | Network | HTTPS | External API with 3-retry resilience |
| Risk Scorer | Rule Engine | Data Dependency | Python | Consumes RuleResult output |
| DB Access Layer | SQLite | I/O | SQL/File | Single-file database on local filesystem |

## Communication Patterns
- **Frontend → Backend**: Async HTTP requests (Streamlit `requests` library → FastAPI endpoints)
- **Backend Internal**: Synchronous Python function calls between components
- **Backend → External**: HTTPS to Gemini API with exponential backoff retry (max 3 attempts)
- **Backend → Storage**: Synchronous SQLite operations via Python `sqlite3` module

## Data Flow Summary
1. **Inbound**: Streamlit UI actions → HTTP POST/GET → FastAPI Router
2. **Processing**: Router dispatches to Generator / Engine / Scorer / Analyzer
3. **Persistence**: All components write through DatabaseAccessLayer → SQLite
4. **Outbound**: FastAPI returns JSON → Streamlit renders tables/charts

---

## Key Design Decisions

| # | Decision | Rationale | Alternatives Considered |
|---|---|---|---|
| 1 | **Direct HTTP** between Streamlit and FastAPI | Clean separation of concerns. Frontend and backend can be developed/tested independently. Enables future migration to a different UI without backend changes. | Shared Python modules (rejected: tight coupling, harder to test in isolation) |
| 2 | **Multi-page Streamlit app** | Each page has a focused responsibility (Dashboard, Analytics, Config, Generate). Improves UX navigation and keeps code modular. | Single-page with tabs (rejected: would create monolithic UI file) |
| 3 | **RESTful resource-based API routes** | Industry standard, self-documenting, easily testable with standard HTTP tools (curl, Postman, pytest). Maps naturally to CRUD operations. | Action-based routes (rejected: less conventional, harder for external consumers) |
| 4 | **Single DatabaseAccessLayer** as abstraction | All components access SQLite through one layer. Simplifies connection management, enables easy migration to PostgreSQL later if needed. | Direct SQLite calls per component (rejected: duplicate code, no central connection pooling) |
| 5 | **Conditional AI escalation** | Only transactions exceeding the risk threshold are sent to Gemini. Minimizes API costs and latency for the 80%+ of transactions that are benign. | Analyze all transactions (rejected: unnecessary API load, cost, and latency) |
| 6 | **3-retry with exponential backoff** | Handles transient Gemini API failures gracefully without blocking the dashboard. Falls back to rule-only scores when retries are exhausted. | No retry / infinite retry (rejected: either too fragile or could hang indefinitely) |
| 7 | **SQLite for all storage** | Single-file database, zero config, runs within 4GB RAM constraint. Perfect for workshop/POC scope. | PostgreSQL (rejected: overhead for local-only deployment), Redis (rejected: not needed for persistence) |

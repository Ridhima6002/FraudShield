# System Architecture

## System Overview
FraudShield is built as a modular Python-based microservice. It uses FastAPI for the API layer and Pydantic for strict domain modeling. The storage is handled by a local SQLite database with Write-Ahead Logging (WAL) enabled for high availability and concurrent reads.

## Architecture Diagram
```mermaid
graph TD
    UI[Streamlit Dashboard] -->|API Calls| API[FastAPI Server: core/server.py]
    API -->|Commands| Core[Core Logic: core/*.py]
    Core -->|Read/Write| DB[(SQLite: fraudshield.db)]
    Core -->|Analyzes| AI[Google Gemini 3.1 Pro]
```

## Component Descriptions
### core/models.py
- **Purpose**: Defines the single source of truth for all domain entities.
- **Responsibilities**: Data validation (Pydantic), INR formatting, risk banding.
- **Type**: Domain Models / Shared.

### core/database.py
- **Purpose**: Persistent storage abstraction.
- **Responsibilities**: Schema initialization, SQLite CRUD operations, WAL management.
- **Type**: Data Access Layer.

### core/rules.py
- **Purpose**: Rule evaluation engine.
- **Responsibilities**: Executing complex conditional checks on transactional data.
- **Type**: Business Logic.

### core/scorer.py
- **Purpose**: Quantitative risk assessment.
- **Responsibilities**: Weighted averaging and normalization.
- **Type**: Business Logic.

## Data Flow
```mermaid
sequenceDiagram
    participant User as Transaction Generator
    participant DB as SQLite Database
    participant Rules as Rule Engine
    participant Scorer as Weighted Scorer
    participant AI as Gemini AI
    
    User->>DB: Save Transactions
    Rules->>DB: Fetch Transactions
    Rules->>Rules: Evaluate Patterns
    Rules->>DB: Save Rule Results
    Scorer->>DB: Aggregate Results
    Scorer->>DB: Update Risk Scores
    AI->>DB: Fetch Flagged (High Risk)
    AI->>AI: AI pattern prediction
    AI->>DB: Save Explanation & Recommendation
```

## Integration Points
- **Google Gemini API**: External REST integration for advanced fraud insight.
- **FastAPI**: Provides the REST exposure point on port 8000.
- **SQLite**: Local file-based RDBMS.

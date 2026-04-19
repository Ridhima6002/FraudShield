# Code Structure

## Build System
- **Type**: pip / venv
- **Configuration**: `requirements.txt` containing FastAPI, Uvicorn, Streamlit, Google Generative AI, Pydantic, Pytest, python-dotenv, and requests.

## Key Classes/Modules
```mermaid
classDiagram
    class DatabaseAccessLayer {
        +save_transactions()
        +get_transactions()
        +_init_schema()
        +WAL_mode
    }
    class RuleBasedFraudEngine {
        +evaluate_all()
        +rules_repo
    }
    class WeightedRiskScorer {
        +calculate_score()
        +assign_risk_band()
    }
    class GeminiAIAnalyzer {
        +analyze_transaction()
        +retry_with_backoff()
    }
    class SyntheticDataGenerator {
        +generate_batch()
        +apply_fraud_patterns()
    }
    DatabaseAccessLayer <.. RuleBasedFraudEngine : Uses
    WeightedRiskScorer <.. RuleBasedFraudEngine : Orchestrates
    GeminiAIAnalyzer <.. FastAPI : Injected into endpoints
```

### Existing Files Inventory
- `core/models.py` - Pydantic models with INR localization logic.
- `core/database.py` - SQLite abstraction with schema and seeding.
- `core/rules.py` - Rule logic for detecting suspicious patterns.
- `core/scorer.py` - Risk aggregation logic.
- `core/generator.py` - Synthetic transaction and user generator.
- `core/analytics.py` - Data aggregation for dashboard metrics.
- `core/ai_client.py` - Gemini 3.1 Pro client with retry logic.
- `core/server.py` - FastAPI application and REST endpoints.
- `tests/conftest.py` - Pytest fixtures and DB setup for testing.

## Design Patterns
### Repository Pattern
- **Location**: `core/database.py`
- **Implementation**: The `DatabaseAccessLayer` encapsulates all SQL logic, providing a clean API to business logic.

### Strategy Pattern (Implicit)
- **Location**: `core/rules.py`
- **Implementation**: Rules are defined as discrete logic chunks that can be enabled/disabled via configuration.

### Exponential Backoff
- **Location**: `core/ai_client.py`
- **Implementation**: Used for Gemini API calls to handle rate limits and transient failures gracefully.

## Critical Dependencies
### pydantic (2.9.0)
- **Purpose**: Data parsing and validation across all layers.
### google-generativeai (0.8.0)
- **Purpose**: Communicating with Gemini Pro.
### fastapi (0.115.0)
- **Purpose**: High-performance REST interface.

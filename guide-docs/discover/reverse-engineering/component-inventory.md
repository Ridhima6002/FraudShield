# Component Inventory

## Application Packages
- **core/** - Principal application package containing all business logic, models, and server implementation.
  - `ai_client.py` - Google Gemini API integration.
  - `analytics.py` - Aggregated metric generation.
  - `database.py` - SQLite persistence layer.
  - `generator.py` - Synthetic transaction simulation logic.
  - `models.py` - Pydantic data entities.
  - `rules.py` - Rule-based fraud detection engine.
  - `scorer.py` - Risk scoring and banding logic.
  - `server.py` - FastAPI entry point and endpoint registry.

## Test Packages
- **tests/** - Full test suite for Unit 1 and the API layer.
  - `conftest.py` - Shared fixtures and database setup.
  - `test_ai_client.py` - Mocks and retries for Gemini.
  - `test_analytics.py` - Verifying math on dashboards.
  - `test_database.py` - CRUD and schema verification.
  - `test_generator.py` - Verifying ₹ logic and patterns.
  - `test_models.py` - Localization and validation tests.
  - `test_rules.py` - Individual rule evaluation tests.
  - `test_scorer.py` - Scoring accuracy tests.
  - `test_server.py` - API integration and endpoint status tests.

## Total Count
- **Total Packages**: 2
- **Application Files**: 8
- **Test Files**: 9
- **Total Files Analyzed**: 17

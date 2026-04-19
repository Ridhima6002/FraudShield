# Dependencies

## Internal Dependencies
```mermaid
graph TD
    API[core/server.py] --> Models[core/models.py]
    API --> DB[core/database.py]
    API --> AI[core/ai_client.py]
    API --> Rules[core/rules.py]
    Tests[tests/] --> API
```

### core/server.py depends on core/ (All)
- **Type**: Runtime
- **Reason**: The API layer orchestrates all core business functions.

### tests/ depends on core/ (All)
- **Type**: Test
- **Reason**: Pytest verified the integrity of the application code via direct imports.

## External Dependencies
### FastAPI
- **Version**: 0.115.0
- **Purpose**: Core API framework.

### google-generativeai
- **Version**: 0.8.0
- **Purpose**: Access to Gemini 3.1 Pro model.

### pydantic
- **Version**: 2.9.0
- **Purpose**: Structured data validation and serialization.

### pytest
- **Version**: 8.3.0
- **Purpose**: Execution and verification of logic.

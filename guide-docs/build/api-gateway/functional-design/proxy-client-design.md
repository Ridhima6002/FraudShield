# Proxy Client Design - Unit 2 Gateway

Design for the internal `core_client.py` that mediates all requests from the API Gateway (`:8000`) to the Core Logic Service (`:8001`).

## HTTP Client Strategy
- **Framework**: `httpx` (Asynchronous).
- **Client Configuration**:
    - **Base URL**: `http://localhost:8001/api`
    - **Timeout**: 30 seconds (to accommodate Gemini AI analysis latency).
    - **Retry Policy**: 3 retries for connection errors.

## Internal Routing Pattern
The `CoreClient` class will provide high-level methods that map exactly to the core business transactions, abstracting the underlying HTTP calls.

### Key Methods
| Gateway Method | Proxy Call (to :8001) | Purpose |
| :--- | :--- | :--- |
| `get_all_transactions()` | `GET /transactions` | Fetch filtered data from DB. |
| `trigger_generation(count)` | `POST /transactions/generate` | Orchestrate high-volume simulation. |
| `run_analysis_pipeline()` | `POST /transactions/analyze` | Trigger rules + scoring + AI. |
| `fetch_rules()` | `GET /rules` | Get active fraud configuration. |
| `update_rule(config)` | `PUT /rules/{id}` | Modify thresholds/weights. |
| `get_summary_stats()` | `GET /analytics/summary` | Fetch dashboard metrics. |

## Error Propagation
- **Status 503 Service Unavailable**: Raised if the Core Service (`:8001`) is down.
- **Pass-through Codes**: 400, 422, and 404 from the Core Service will be propagated exactly to the Gateway client for consistent API contracts.

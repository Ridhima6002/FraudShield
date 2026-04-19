# Route Decomposition - Unit 2 Gateway

Folder structure and endpoint mapping for the modular API Gateway refactor.

## Project Structure
```
api/
├── __init__.py           # Package setup
├── main.py               # FastAPI App instance and CORS
├── core_client.py        # Proxy client to :8001
├── schema.py             # API request/response models
└── routers/
    ├── transactions.py   # GET /, POST /generate
    ├── rules.py          # GET /, PUT /{id}
    ├── analytics.py      # GET /summary
    └── ai.py             # POST /analyze
```

## Endpoint Mapping Table

| Endpoint | File Location | Responsibility |
| :--- | :--- | :--- |
| `GET /api/transactions` | `routers/transactions.py` | Filtering and retrieval of transaction history. |
| `POST /api/transactions/generate` | `routers/transactions.py` | Trigger simulation of test data. |
| `GET /api/rules` | `routers/rules.py` | Fetch active fraud rules. |
| `PUT /api/rules/{id}` | `routers/rules.py` | Config updates for thresholds/weights. |
| `GET /api/analytics/summary` | `routers/analytics.py` | Dashboard metrics and distributions. |
| `POST /api/transactions/analyze` | `routers/ai.py` | Orchestration of the rules+scoring+AI pipeline. |
| `GET /api/health` | `main.py` | Gateway health check. |

## Initialization Flow
1. `api_gateway.py` (Root) imports `api.main.app`.
2. `api.main` imports `api.routers.*` to register routers.
3. `api.routers.*` inject an instance of `CoreClient` from `api.core_client`.

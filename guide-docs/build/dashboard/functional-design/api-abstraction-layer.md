# API Abstraction Layer - Unit 3 Dashboard

Design for the internal `api_client.py` that mediates all requests from the Dashboard UI (`:8501`) to the API Gateway (`:8000`).

## Connection Strategy
- **Framework**: `requests` (Synchronous, matching Streamlit's linear execution model).
- **Client Configuration**:
    - **Base URL**: `http://localhost:8000/api`
    - **Timeout**: 60 seconds (Extended for high-latency AI analysis).
    - **Retry Policy**: 2 retries for connection errors.

## UI Data Injection Pattern
The `FraudShieldAPI` class will provide a set of methods that the Streamlit pages will call to populate their state.

### Key Methods & Call Context
| UI Method | Gateway Endpoint | Page Consumer |
| :--- | :--- | :--- |
| `get_health()` | `GET /health` | `Home.py` |
| `get_transactions(filters)` | `GET /transactions` | `1_Dashboard.py` |
| `get_rules()` | `GET /rules` | `3_Configuration.py` |
| `update_rule(id, config)` | `PUT /rules/{id}` | `3_Configuration.py` |
| `get_analytics()` | `GET /analytics/summary` | `2_Analytics.py` |
| `generate_data(count)` | `POST /transactions/generate` | `4_Data_Control.py` |
| `run_ai_analysis()` | `POST /transactions/analyze` | `4_Data_Control.py` |

## Error Management
- **Connection Errors**: Display a `st.error` alert with instructions to start the Gateway.
- **Malformed Data**: Fallback to empty dataframes with a warning message.
- **Timeout Feedback**: Use `st.spinner` with custom text explaining the AI analysis delay.

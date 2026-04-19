# API Documentation

## REST APIs (FastAPI)

### Health Check
- **Method**: GET
- **Path**: `/api/health`
- **Purpose**: Verify service availability.
- **Response**: `{"status": "healthy", "timestamp": "ISO8601"}`

### Generate Data
- **Method**: POST
- **Path**: `/api/transactions/generate`
- **Purpose**: Batch generate synthetic transactions.
- **Request**: `{"count": 1000}`
- **Response**: Summary of generated data counts.

### Analyze Fraud
- **Method**: POST
- **Path**: `/api/transactions/analyze`
- **Purpose**: Run rule engine and AI analysis on all pending transactions.
- **Response**: Counts of transactions in each risk band.

### Get Transactions
- **Method**: GET
- **Path**: `/api/transactions`
- **Purpose**: Paginated/filtered transaction list.
- **Query Params**: `risk_band`, `status`, `user_id`.
- **Response**: List of `Transaction` objects.

### Analytics Summary
- **Method**: GET
- **Path**: `/api/analytics/summary`
- **Purpose**: High-level metrics for dashboard cards.
- **Response**: JSON with total, flagged, average score, and distribution.

### Get/Update Rules
- **Method**: GET / PUT
- **Path**: `/api/rules`
- **Purpose**: Manage fraud detection thresholds and weights.
- **Response**: List of `RuleConfig` objects.

## Data Models (Pydantic)

### Transaction
- **Fields**: `id`, `user_id`, `amount`, `merchant_name`, `city`, `timestamp`, `risk_score`, `risk_band`, `status`.
- **Validation**: `amount > 0`, `risk_score (0-100)`.
- **Localization**: Automatic `amount_display` in ₹ using Indian numbering system.

### AIAnalysis
- **Fields**: `transaction_id`, `ai_response`, `pattern_explanation`, `recommendation`, `status`.
- **Purpose**: Stores deep-dive insights from Gemini Pro.

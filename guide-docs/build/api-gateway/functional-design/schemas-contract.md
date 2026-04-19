# API Contract Schemas - Unit 2 Gateway

Definition of the Pydantic models for the public-facing API Gateway contracts and their relationship to internal core models.

## Separation of Concerns
The Gateway uses its own `schema.py` to decouple the external API contract from internal database models. This allows us to change the DB schema without breaking external integrations (like the Unit 3 Dashboard).

## Key API Schemas

### TransactionResponse
Used for all transaction list responses with INR localization applied.
- `id`: UUID.
- `amount`: float (Raw).
- `amount_display`: string (₹ formatted).
- `risk_score`: float (0-100).
- `risk_band`: string (Low, Medium, High, Critical).
- `status`: string (Pending, Analyzed, Flagged).

### RuleUpdateRequest
Used for modifying rule thresholds.
- `threshold`: float (Optional).
- `weight`: float (0-1 range).
- `enabled`: boolean.

### AnalyticsSummaryResponse
- `total_transactions`: int.
- `average_risk_score`: float.
- `fraud_distribution`: dict mapping band names to percentages.
- `top_flagged_merchants`: list of objects {name, count}.

## Mapping Logic
The Gateway will automatically map incoming JSON to these schemas and then translate them into request payloads for the `CoreClient`.

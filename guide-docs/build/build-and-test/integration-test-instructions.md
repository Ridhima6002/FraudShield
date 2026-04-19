# Integration Test Instructions

## Purpose
Test interactions between the Core Engine logic and the Internal HTTP Server (API Gateway endpoints).

## Test Scenarios

### Scenario 1: Generate Data → Evaluate Rules
- **Description**: Verifies that generated synthetic data correctly passes into the database, evaluates against thresholds, and updates statuses.
- **Setup**: Start a clean `fraudshield_test.db` instance.
- **Test Steps**:
  1. POST `/api/transactions/generate` with count 50.
  2. POST `/api/transactions/analyze`
  3. GET `/api/transactions` and verify scored fields.
- **Expected Results**: All 50 transactions are analyzed, given a risk band, and risk scores match algorithmic logic.
- **Cleanup**: Delete `fraudshield_test.db`.

## Setup Integration Test Environment

### 1. Start Internal HTTP Server
```powershell
# Start Uvicorn application
python core/server.py
```

### 2. Configure Client
```powershell
# API available at:
$env:API_URL="http://localhost:8000"
```

## Run Integration Tests

### 1. Execute Integration Test Suite
```powershell
# Handled automatically via FastAPI TestClient in test_server.py
python -m pytest tests/test_server.py -v
```

### 2. Verify Service Interactions
- **Test Scenarios**: Tests cover mocked DB transactions, data generation endpoint, scoring endpoints, and rules configuration endpoint.
- **Expected Results**: Returns 200/201 Success codes.

### 3. Cleanup
```powershell
# Stop server (Ctrl+C)
```

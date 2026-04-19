"""
Integration tests for the Decoupled API Gateway (Unit 2).
Verifies that the Gateway (@ :8000) correctly proxies requests to 
the Core Service (@ :8001) using the CoreClient.
"""
import pytest
import httpx
from fastapi.testclient import TestClient
from api.main import app

# The Gateway uses the CoreClient which expects the Core Service on :8001.
# For these integration tests, we use the FastAPI TestClient for the Gateway.
client = TestClient(app)

def test_gateway_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert "Gateway" in response.json()["service"]

@pytest.mark.asyncio
async def test_gateway_to_core_proxy():
    """
    Verify Gateway -> Core Client communication by mocking the internal 
    service response from port :8001.
    """
    from unittest.mock import patch, MagicMock
    
    # Mock Response object
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = [{"id": "t1", "amount": 5000.0, "risk_score": 10.0, "risk_band": "Low", "status": "Analyzed", "merchant_name": "Test", "merchant_category": "Test", "city": "Test", "timestamp": "2024"}]
    mock_resp.raise_for_status = MagicMock()

    # Patch the AsyncClient.get call
    with patch("httpx.AsyncClient.get", return_value=mock_resp):
        response = client.get("/api/transactions")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["id"] == "t1"

def test_api_schemas_integrity():
    """Verify that the Gateway schemas are initialized correctly."""
    from api.schema import TransactionResponse
    sample = {
        "id": "123", "amount": 100.0, "merchant_name": "Test",
        "merchant_category": "Retail", "city": "Mumbai",
        "timestamp": "2024-01-01", "risk_score": 10.0,
        "risk_band": "Low", "status": "Analyzed"
    }
    obj = TransactionResponse(**sample)
    assert obj.id == "123"

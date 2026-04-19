"""
Verification Suite for Unit 3 Dashboard Logic.
Ensures API client and Charting engine are sound.
"""
import pytest
from unittest.mock import MagicMock
from dashboard.api_client import FraudShieldAPI
from dashboard.charts import VisualEngine

def test_api_client_initialization():
    api = FraudShieldAPI("http://test:8000/api")
    assert api.base_url == "http://test:8000/api"
    assert api.timeout == 60

def test_chart_engine_gauge():
    fig = VisualEngine.create_risk_gauge(75.5)
    assert fig is not None
    assert fig.data[0].value == 75.5

def test_chart_engine_trend_empty():
    fig = VisualEngine.create_fraud_trend_chart([])
    assert fig is None

def test_chart_engine_trend_populated():
    data = [{"date": "2024-01-01", "fraud_rate": 5.0}]
    fig = VisualEngine.create_fraud_trend_chart(data)
    assert fig is not None
    assert fig.data[0].x[0] == "2024-01-01"

def test_chart_engine_risk_dist():
    data = [{"band": "Low", "count": 10}, {"band": "High", "count": 2}]
    fig = VisualEngine.create_risk_distribution_chart(data)
    assert fig is not None
    # Check if labels match
    assert "Low" in fig.data[0].labels

if __name__ == "__main__":
    print("Running Dashboard Logic Tests...")
    pytest.main([__file__])
    print("Testing complete.")

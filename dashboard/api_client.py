"""
FraudShield API Client - Unit 3 Dashboard
Mediates all requests from Streamlit to the Gateway (@ :8000).
"""
import requests
import logging
from typing import List, Dict, Any, Optional

class FraudShieldAPI:
    """Synchronous API wrapper for the Unit 2 Gateway."""

    def __init__(self, base_url: str = "http://localhost:8000/api"):
        self.base_url = base_url
        self.timeout = 60  # Extended for Gemini AI processing

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Any:
        try:
            response = requests.get(f"{self.base_url}{endpoint}", params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logging.error(f"API GET Error [{endpoint}]: {e}")
            raise Exception(f"Connection to Gateway failed: {str(e)}")

    def _post(self, endpoint: str, json_data: Optional[Dict] = None) -> Any:
        try:
            response = requests.post(f"{self.base_url}{endpoint}", json=json_data, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logging.error(f"API POST Error [{endpoint}]: {e}")
            raise Exception(f"Command failed: {str(e)}")

    def _put(self, endpoint: str, json_data: Optional[Dict] = None) -> Any:
        try:
            response = requests.put(f"{self.base_url}{endpoint}", json=json_data, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logging.error(f"API PUT Error [{endpoint}]: {e}")
            raise Exception(f"Update failed: {str(e)}")

    # --- Endpoints ---

    def get_health(self) -> Dict:
        return self._get("/health")

    def get_transactions(self, filters: Optional[Dict] = None) -> List[Dict]:
        return self._get("/transactions", params=filters)

    def generate_transactions(self, count: int) -> Dict:
        return self._post("/transactions/generate", json_data={"count": count})

    def analyze_transactions(self) -> Dict:
        return self._post("/transactions/analyze")

    def get_rules(self) -> List[Dict]:
        return self._get("/rules")

    def update_rule(self, rule_id: str, config: Dict) -> Dict:
        return self._put(f"/rules/{rule_id}", json_data=config)

    def get_analytics(self) -> Dict:
        return self._get("/analytics/summary")

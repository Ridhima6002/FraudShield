"""
Internal HTTP Client for the FraudShield API Gateway.
Proxies all requests to the Core Service running on port 8001.
"""
import httpx
from typing import List, Optional, Dict, Any
from api.schema import (
    TransactionResponse, GenerateRequest, GenerateResponse,
    AnalyzeResponse, RuleConfig, AnalyticsSummary
)

class CoreClient:
    """Async client for communicating with the internal Core Engine service."""
    
    def __init__(self, base_url: str = "http://localhost:8001/api"):
        self.base_url = base_url
        self.timeout = httpx.Timeout(30.0, connect=5.0)

    async def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(f"{self.base_url}{endpoint}", params=params)
            response.raise_for_status()
            return response.json()

    async def _post(self, endpoint: str, data: Optional[Dict] = None) -> Dict:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(f"{self.base_url}{endpoint}", json=data)
            response.raise_for_status()
            return response.json()

    async def _put(self, endpoint: str, data: Optional[Dict] = None) -> Dict:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.put(f"{self.base_url}{endpoint}", json=data)
            response.raise_for_status()
            return response.json()

    async def get_transactions(self, filters: Optional[Dict] = None) -> List[TransactionResponse]:
        data = await self._get("/transactions", params=filters)
        return [TransactionResponse(**txn) for txn in data]

    async def generate_transactions(self, count: int) -> GenerateResponse:
        data = await self._post("/transactions/generate", data={"count": count})
        return GenerateResponse(**data)

    async def analyze_transactions(self) -> AnalyzeResponse:
        data = await self._post("/transactions/analyze")
        return AnalyzeResponse(**data)

    async def get_rules(self) -> List[RuleConfig]:
        data = await self._get("/rules")
        return [RuleConfig(**r) for r in data]

    async def update_rule(self, rule_id: str, config: RuleConfig) -> Dict:
        return await self._put(f"/rules/{rule_id}", data=config.model_dump())

    async def get_analytics_summary(self) -> AnalyticsSummary:
        data = await self._get("/analytics/summary")
        return AnalyticsSummary(**data)

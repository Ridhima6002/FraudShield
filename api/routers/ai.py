"""
AI Analysis Route Handlers for the Unit 2 API Gateway.
"""
from fastapi import APIRouter, HTTPException
from api.schema import AnalyzeResponse
from api.core_client import CoreClient

router = APIRouter(prefix="/transactions", tags=["AI Analysis"])
core = CoreClient()

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_transactions():
    """Trigger the rules + scoring + AI analysis pipeline via Core Service."""
    try:
        return await core.analyze_transactions()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

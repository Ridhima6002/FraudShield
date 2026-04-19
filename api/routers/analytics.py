"""
Analytics Route Handlers for the Unit 2 API Gateway.
"""
from fastapi import APIRouter, HTTPException
from api.schema import AnalyticsSummary
from api.core_client import CoreClient

router = APIRouter(prefix="/analytics", tags=["Analytics"])
core = CoreClient()

@router.get("/summary", response_model=AnalyticsSummary)
async def get_analytics_summary():
    try:
        return await core.get_analytics_summary()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

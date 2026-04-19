"""
Transaction Route Handlers for the Unit 2 API Gateway.
"""
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from api.schema import TransactionResponse, GenerateRequest, GenerateResponse
from api.core_client import CoreClient

router = APIRouter(prefix="/transactions", tags=["Transactions"])
core = CoreClient()

@router.get("", response_model=List[TransactionResponse])
async def get_transactions(
    risk_band: Optional[str] = Query(None, description="Filter by risk band"),
    status: Optional[str] = Query(None, description="Filter by status"),
    min_score: Optional[float] = Query(None, description="Min risk score"),
    user_id: Optional[str] = Query(None, description="Filter by user ID")
):
    try:
        filters = {}
        if risk_band: filters["risk_band"] = risk_band
        if status: filters["status"] = status
        if min_score is not None: filters["min_score"] = min_score
        if user_id: filters["user_id"] = user_id
        
        return await core.get_transactions(filters)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

@router.post("/generate", response_model=GenerateResponse, status_code=201)
async def generate_transactions(request: GenerateRequest = GenerateRequest()):
    try:
        return await core.generate_transactions(request.count)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

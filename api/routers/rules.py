"""
Rule Configuration Route Handlers for the Unit 2 API Gateway.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from api.schema import RuleConfig
from api.core_client import CoreClient

router = APIRouter(prefix="/rules", tags=["Rules"])
core = CoreClient()

@router.get("", response_model=List[RuleConfig])
async def get_rules():
    try:
        return await core.get_rules()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

@router.put("/{rule_id}")
async def update_rule(rule_id: str, config: RuleConfig):
    try:
        return await core.update_rule(rule_id, config)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Core Service Error: {str(e)}")

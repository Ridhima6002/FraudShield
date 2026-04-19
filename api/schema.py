"""
Pydantic schemas for the Unit 2 API Gateway contracts.
Decoupled from core database models to allow contract flexibility.
"""
from pydantic import BaseModel, Field
from typing import List, Optional

# --- Transactions ---

class TransactionResponse(BaseModel):
    id: str
    amount: float
    merchant_name: str
    merchant_category: str
    city: str
    timestamp: str
    risk_score: float
    risk_band: str
    status: str

class GenerateRequest(BaseModel):
    count: int = Field(10, ge=1, le=1000)

class GenerateResponse(BaseModel):
    message: str
    count: int
    suspicious_count: int
    normal_count: int

class AnalyzeResponse(BaseModel):
    message: str
    total_analyzed: int
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0

# --- Rules ---

class RuleConfig(BaseModel):
    rule_id: str
    rule_name: str
    description: str
    threshold: float
    weight: float
    enabled: bool

# --- Analytics ---

class RiskDistribution(BaseModel):
    Low: float
    Medium: float
    High: float
    Critical: float

class CategoryBreakdown(BaseModel):
    category: str
    total_count: int
    flagged_count: int

class MerchantAnalytic(BaseModel):
    merchant_name: str
    total_count: int
    flagged_count: int

class FraudTrend(BaseModel):
    date: str
    total_count: int
    flagged_count: int
    fraud_rate: float

class AnalyticsSummary(BaseModel):
    total_transactions: int
    flagged_transactions: int
    average_risk_score: float
    fraud_distribution: RiskDistribution
    category_breakdown: List[CategoryBreakdown]
    top_merchants: List[MerchantAnalytic]
    fraud_trend: List[FraudTrend]

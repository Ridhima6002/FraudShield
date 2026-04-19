"""
FraudShield Domain Models
Pydantic models for all core entities.
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum
from datetime import datetime
import uuid


class RiskBand(str, Enum):
    """Risk severity classification bands."""
    LOW = "Low"           # 0-30
    MEDIUM = "Medium"     # 31-60
    HIGH = "High"         # 61-80
    CRITICAL = "Critical" # 81-100


class AnalysisStatus(str, Enum):
    """Status of Gemini AI analysis."""
    PENDING = "Pending"
    SUCCESS = "Success"
    FAILED = "Failed"


class Transaction(BaseModel):
    """A single bank transaction with Indian localization."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    amount: float = Field(gt=0, description="Amount in INR")
    amount_display: str = Field(default="", description="Formatted ₹ string")
    merchant_name: str
    merchant_category: str
    city: str
    timestamp: datetime
    hour: int = Field(ge=0, le=23, description="Extracted hour (0-23)")
    risk_score: float = Field(default=0.0, ge=0, le=100)
    risk_band: str = Field(default=RiskBand.LOW.value)
    status: str = Field(default="Pending")

    @staticmethod
    def format_inr(amount: float) -> str:
        """Format amount with ₹ symbol and Indian comma grouping.

        Indian numbering: ₹1,50,000 (not ₹150,000)
        """
        is_negative = amount < 0
        amount = abs(amount)
        amount_int = int(amount)
        decimal_part = round(amount - amount_int, 2)

        s = str(amount_int)
        if len(s) <= 3:
            formatted = s
        else:
            # Last 3 digits
            last_three = s[-3:]
            remaining = s[:-3]
            # Group remaining in pairs from right
            groups = []
            while remaining:
                groups.append(remaining[-2:])
                remaining = remaining[:-2]
            groups.reverse()
            formatted = ",".join(groups) + "," + last_three

        if decimal_part > 0:
            decimal_str = f"{decimal_part:.2f}"[1:]  # ".XX"
            formatted += decimal_str

        prefix = "-" if is_negative else ""
        return f"{prefix}₹{formatted}"


class UserProfile(BaseModel):
    """A synthetic bank account holder's historical behavior."""
    user_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    usual_cities: List[str] = Field(default_factory=list)
    usual_categories: List[str] = Field(default_factory=list)
    transaction_count: int = Field(default=0)


class RuleConfig(BaseModel):
    """Configurable fraud detection rule with threshold and weight."""
    rule_id: str
    rule_name: str
    description: str
    threshold: float = Field(default=0.0)
    weight: float = Field(ge=0.0, le=1.0)
    enabled: bool = Field(default=True)


class RuleResult(BaseModel):
    """Outcome of evaluating a single rule against a transaction."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    transaction_id: str
    rule_id: str
    triggered: bool
    details: str = Field(default="")


class AIAnalysis(BaseModel):
    """Gemini API analysis result for a high-risk transaction."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    transaction_id: str
    prompt_sent: str = Field(default="")
    ai_response: str = Field(default="")
    pattern_explanation: str = Field(default="")
    recommendation: str = Field(default="")
    retry_count: int = Field(default=0)
    status: str = Field(default=AnalysisStatus.PENDING.value)
    analyzed_at: Optional[datetime] = None


# --- Request/Response models for API ---

class GenerateRequest(BaseModel):
    """Request body for transaction generation."""
    count: int = Field(default=1000, ge=1, le=10000)


class GenerateResponse(BaseModel):
    """Response for transaction generation."""
    message: str
    count: int
    suspicious_count: int
    normal_count: int


class AnalyzeResponse(BaseModel):
    """Response for fraud analysis."""
    message: str
    total_analyzed: int
    critical_count: int
    high_count: int
    medium_count: int
    low_count: int


class AnalyticsSummary(BaseModel):
    """Aggregated analytics data for dashboard."""
    total_transactions: int = 0
    flagged_count: int = 0
    average_score: float = 0.0
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0
    fraud_rate_trend: List[dict] = Field(default_factory=list)
    category_breakdown: List[dict] = Field(default_factory=list)
    risk_distribution: List[dict] = Field(default_factory=list)
    top_flagged_merchants: List[dict] = Field(default_factory=list)

"""
FraudShield Core Engine Internal Service
FastAPI service running on port 8001 for internal Gateway use.
"""
from fastapi import FastAPI, HTTPException, Query
from typing import Optional
from core.database import DatabaseAccessLayer
from core.generator import SyntheticDataGenerator
from core.rules import RuleBasedFraudEngine
from core.scorer import WeightedRiskScorer
from core.ai_client import GeminiAIAnalyzer
from core.analytics import AnalyticsEngine
from core.models import (
    Transaction, RuleConfig, GenerateRequest, GenerateResponse,
    AnalyzeResponse, AnalyticsSummary
)

app = FastAPI(title="FraudShield Core Service", version="1.0.0")

# Initialize core components
db = DatabaseAccessLayer("fraudshield.db")
generator = SyntheticDataGenerator()
engine = RuleBasedFraudEngine(db)
scorer = WeightedRiskScorer()
analyzer = GeminiAIAnalyzer()
analytics = AnalyticsEngine(db)

@app.get("/api/transactions")
async def get_transactions(
    risk_band: Optional[str] = None,
    status: Optional[str] = None,
    min_score: Optional[float] = None,
    user_id: Optional[str] = None
):
    filters = {}
    if risk_band: filters["risk_band"] = risk_band
    if status: filters["status"] = status
    if min_score is not None: filters["min_score"] = min_score
    if user_id: filters["user_id"] = user_id
    
    transactions = db.get_transactions(filters if filters else None)
    return [txn.model_dump() for txn in transactions]

@app.post("/api/transactions/generate", response_model=GenerateResponse)
async def generate_transactions(request: GenerateRequest = GenerateRequest()):
    transactions, profiles = generator.generate_transactions(request.count)
    db.save_user_profiles(profiles)
    db.save_transactions(transactions)
    
    return GenerateResponse(
        message=f"Generated {request.count} transactions",
        count=request.count,
        suspicious_count=int(request.count * 0.20),
        normal_count=request.count - int(request.count * 0.20)
    )

@app.post("/api/transactions/analyze", response_model=AnalyzeResponse)
async def analyze_transactions():
    transactions = db.get_transactions({"status": "Pending"})
    if not transactions:
        return AnalyzeResponse(message="No pending transactions", total_analyzed=0)
        
    rules = db.get_rule_configs()
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    
    for txn in transactions:
        profile = db.get_user_profile(txn.user_id)
        recent_txns = db.get_transactions({"user_id": txn.user_id})
        
        rule_results = engine.evaluate_transaction(txn, rules, profile, recent_txns)
        db.save_rule_results(rule_results)
        
        score, band = scorer.score_transaction(rule_results, rules)
        db.update_transaction_scores(txn.id, score, band, "Analyzed")
        txn.risk_score = score
        txn.risk_band = band
        counts[band] += 1
        
        if score >= 81:
            ai_result = analyzer.analyze_transaction(txn, rule_results, profile)
            db.save_analysis_result(ai_result)
            
    return AnalyzeResponse(
        message=f"Analyzed {len(transactions)} transactions",
        total_analyzed=len(transactions),
        **{f"{k.lower()}_count": v for k,v in counts.items()}
    )

@app.get("/api/rules")
async def get_rules():
    return [r.model_dump() for r in db.get_rule_configs()]

@app.put("/api/rules/{rule_id}")
async def update_rule(rule_id: str, config: RuleConfig):
    db.update_rule_config(rule_id, config)
    return {"message": "Updated"}

@app.get("/api/analytics/summary", response_model=AnalyticsSummary)
async def get_analytics_summary():
    return analytics.get_full_analytics()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

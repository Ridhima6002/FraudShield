"""
Main FastAPI Application for the Unit 2 API Gateway.
Registers all modular routes and configures CORS.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import transactions, rules, analytics, ai

app = FastAPI(
    title="FraudShield Gateway",
    description="Modular Proxy Gateway for Banking Fraud Detection",
    version="2.0.0"
)

# CORS configuration for Dashboard UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register specialized routers with global /api prefix
app.include_router(transactions.router, prefix="/api")
app.include_router(rules.router, prefix="/api")
app.include_router(analytics.router, prefix="/api")
app.include_router(ai.router, prefix="/api")

@app.get("/api/health", tags=["General"])
async def health_check():
    return {
        "status": "healthy",
        "service": "FraudShield API Gateway (Modular)",
        "version": "2.0.0"
    }

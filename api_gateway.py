"""
FraudShield API Gateway Entry Point
Starts the modular FastAPI gateway on port 8000.
"""
import uvicorn
from api.main import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

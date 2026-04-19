# FraudShield: AI-Powered Forensic Fraud Detection

FraudShield is a high-fidelity fraud detection and forensic analysis platform designed for banking transactions in the Indian BFSI (Banking, Financial Services, and Insurance) context. It combines deterministic rule-based detection with advanced AI-driven forensics using Google Gemini 3.1 Pro.

## 🚀 Key Features

- **Synthetic Transaction Simulation**: Generates realistic UPI and card transaction datasets using ₹ (INR) currency and Indian merchant contexts.
- **Multi-Level Detection Engine**:
    - **Rule-Based**: High-velocity checks, geographic anomalies, unusual hours, and merchant mismatch.
    - **Scoring Algorithm**: Weighted risk assessment resulting in quantized risk bands (Low to Critical).
- **AI Forensics**: Deep-dive analysis of high-risk transactions using Large Language Models to provide explanations and recovery recommendations.
- **Professional Analytics Dashboard**: A Streamlit-based UI featuring risk distribution charts, suspicious transaction ledgers, and forensic detail panels.

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python 3.13)
- **Frontend**: Streamlit
- **Database**: SQLite (Write-Ahead Logging enabled)
- **AI Engine**: Google Generative AI (Gemini 1.5/3.1 Pro)
- **Testing**: Pytest (Full domain and integration suite)

## 🏗️ System Architecture

```mermaid
flowchart TD
    Generator[Synthetic Data Generator] --> DB[(SQLite Database)]
    Engine[Fraud Rule Engine] --> DB
    Scorer[Risk Scorer] --> DB
    AI[Gemini Forensics] --> DB
    
    API[FastAPI Gateway] -->|Fetch/Analyze| DB
    UI[Streamlit Dashboard] -->|API Calls| API
```

## 📦 Getting Started

### Prerequisites
- Python 3.11+ (Optimized for 3.13)
- Google Gemini API Key

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/FraudShield.git
   cd FraudShield
   ```

2. **Setup virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Update your `.env` file (see `.env.example`) with your Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_key_here
   ```

### 🚀 Launching the System

You can start the full ecosystem (Core Service, API Gateway, and Dashboard) using the orchestrator:

```bash
python start_all.py
```

- **Dashboard**: [http://localhost:8501](http://localhost:8501)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 🧪 Running Tests

FraudShield comes with a comprehensive test suite covering domain entities, business logic, and API endpoints.

```bash
pytest
```

## 📜 License
This project is for forensic analysis and simulation purposes in the BFSI sector. See the development methodology in `gemini.md` for more details.

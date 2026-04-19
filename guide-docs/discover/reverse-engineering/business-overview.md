# Business Overview

## Business Context Diagram
```mermaid
flowchart LR
    Bank["Digital Banking System"] -->|Transactions| FraudShield["FraudShield Engine"]
    FraudShield -->|Risk Signals| Rules["Rule Engine"]
    Rules -->|Flagged Events| AI["Gemini AI Pattern Analyzer"]
    AI -->|Insights| Analyst["Fraud Investigator (Maya)"]
    FraudShield -->|Aggregated Data| Analytics["Business Dashboard"]
```

## Business Description
- **Business Description**: FraudShield is a specialized BFSI fraud monitoring and analytics solution mandated for Indian banks. It provides a multi-layered defense mechanism starting from rapid rule-based detection to advanced AI-driven pattern explanation.
- **Business Transactions**:
    - **Transaction Generation**: Simulating diverse banking activity including low-risk, high-risk, and complex fraud patterns (smurfing, account takeover).
    - **Fraud Screening**: Real-time evaluation of transactions against velocity, geo-spatial, and value-based thresholds.
    - **Risk Scoring**: Quantitative assessment of risk level using weighted averaging to prioritize investigator bandwidth.
    - **AI Deep Investigation**: Automated root-cause analysis of flagged transactions to identify sophisticated fraud rings.
    - **Compliance Reporting**: Generation of fraud rate trends and merchant risk distribution for regulatory oversight.

## Business Dictionary
- **Risk Band**: A classification (Low, Medium, High, Critical) representing the severity of a fraudulent signal.
- **Velocity Check**: Monitoring the frequency of transactions within a tight time window (e.g., 3 in 10 minutes).
- **Geo-Anomaly**: A mismatch between a transaction location and a user's historical "usual cities".

## Component Level Business Descriptions
### core/
- **Purpose**: Acts as the "Brain" of the FraudShield system, housing all business rules and scoring logic.
- **Responsibilities**: Data validation, rule execution, risk normalization, and AI client orchestration.
### core/server.py (Internal HTTP Server)
- **Purpose**: Provides a standard interface for external systems and the dashboard UI to interact with the engine.
- **Responsibilities**: REST API surface, request routing, and data serving.
### tests/
- **Purpose**: Ensures the engineering integrity and accuracy of the fraud detection logic.
- **Responsibilities**: Unit and integration level verification of all business rules.

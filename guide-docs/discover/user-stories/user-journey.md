# User Journey: FraudShield Business Workflow

```mermaid
flowchart TD
    %% Clean Professional Styling
    classDef analyst fill:#1E88E5,stroke:#0D47A1,stroke-width:2px,color:#fff,rx:5,ry:5
    classDef system fill:#43A047,stroke:#1B5E20,stroke-width:2px,color:#fff,rx:5,ry:5
    classDef data fill:#FFB300,stroke:#FF6F00,stroke-width:2px,color:#fff,rx:5,ry:5
    classDef decision fill:#8E24AA,stroke:#4A148C,stroke-width:2px,color:#fff
    
    %% Phase 1: Setup
    subgraph Setup ["1. Configuration & Data Injection"]
        A1(["Trigger Synthetic Data Gen"]):::analyst
        A2(["Configure Rule Thresholds"]):::analyst
    end

    %% Phase 2: Core Processing
    subgraph Engine ["2. Automated Fraud Analysis Engine"]
        S1[("SQLite Datastore")]:::data
        S2["Rule Engine Evaluates & Scores"]:::system
        D1{"Risk Score > Config Threshold?"}:::decision
        S3["Gemini API Pattern Request"]:::system
        S4{"API Stable?"}:::decision
        S5["Perform 3-Retry Fallback"]:::system
        S6["Persist AI Insights"]:::system
    end

    %% Phase 3: Investigation
    subgraph Dashboard ["3. Analyst Investigation & Operations"]
        V1["View Color-Coded Triage Dashboard"]:::analyst
        V2["Filter Highest Risk Transactions"]:::analyst
        V3["Review Natural Language AI Patterns"]:::analyst
        V4["Execute Macro Trend Reporting"]:::analyst
    end

    %% Logical Flow Mapping
    A1 -->|1,000 Records| S1
    A2 -->|Save Settings| S1
    
    S1 -->|Read Batch| S2
    S2 --> D1
    
    D1 -- "High Risk" --> S3
    D1 -- "Low Risk" --> V1
    
    S3 --> S4
    S4 -- "Pass" --> S6
    S4 -- "Fail" --> S5
    S5 -- "Retry Exhausted" --> V1
    S5 -- "Resolved" --> S6
    S6 --> V1
    
    V1 --> V2
    V2 --> V3
    V3 --> V4
```

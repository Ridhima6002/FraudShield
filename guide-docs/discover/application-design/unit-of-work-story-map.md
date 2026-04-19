# Unit of Work — Story Map

## Story-to-Unit Assignment

```mermaid
flowchart LR
    classDef unit1 fill:#1E88E5,stroke:#0D47A1,stroke-width:2px,color:#fff
    classDef unit2 fill:#43A047,stroke:#1B5E20,stroke-width:2px,color:#fff
    classDef unit3 fill:#FF7043,stroke:#BF360C,stroke-width:2px,color:#fff
    classDef story fill:#FFF9C4,stroke:#F9A825,stroke-width:2px,color:#000

    subgraph U1 ["Unit 1: Core Engine"]
        S1["Story 1: Generate Synthetic Data"]:::story
        S2["Story 2: Configure Rule Thresholds"]:::story
        S3["Story 3: Weighted Risk Score"]:::story
        S4["Story 4: AI Explanation"]:::story
        S5["Story 5: Resilient AI"]:::story
    end

    subgraph U2 ["Unit 2: API Gateway"]
        S1b["Story 1: Generate Data (API)"]:::story
        S2b["Story 2: Config Rules (API)"]:::story
        S3b["Story 3: Analysis (API)"]:::story
        S6b["Story 6: Transactions (API)"]:::story
        S7b["Story 7: Analytics (API)"]:::story
    end

    subgraph U3 ["Unit 3: Dashboard UI"]
        S1c["Story 1: Generate Button"]:::story
        S2c["Story 2: Config Page"]:::story
        S6["Story 6: Flagged Table"]:::story
        S7["Story 7: Risk Trends"]:::story
    end

    style U1 fill:#BBDEFB,stroke:#1565C0,stroke-width:3px
    style U2 fill:#C8E6C9,stroke:#2E7D32,stroke-width:3px
    style U3 fill:#FFCCBC,stroke:#BF360C,stroke-width:3px
```

## Detailed Mapping

| Story | Title | Unit 1 (Core) | Unit 2 (API) | Unit 3 (UI) |
|---|---|---|---|---|
| **Story 1** | Generate Synthetic Data | ✅ Generator logic + DB persistence | ✅ POST endpoint | ✅ Generate button + status |
| **Story 2** | Configure Rule Thresholds | ✅ DB read/write for configs | ✅ GET/PUT endpoints | ✅ Config editor page |
| **Story 3** | Weighted Risk Score | ✅ Rule engine + scorer logic | ✅ POST analyze endpoint | — |
| **Story 4** | AI Explanation | ✅ Gemini prompt + API call | — (via analyze) | — (displayed in Dashboard) |
| **Story 5** | Resilient AI | ✅ 3-retry with backoff | — | — |
| **Story 6** | Flagged Transactions Table | — | ✅ GET transactions endpoint | ✅ Color-coded table + filters |
| **Story 7** | Risk Trends Analytics | — | ✅ GET analytics endpoint | ✅ Charts + trend visualization |

## Coverage Verification
- ✅ **All 7 stories** are assigned to at least one unit
- ✅ **No orphan stories** — every story has a clear implementation home
- ✅ **Cross-cutting stories** (1, 2) span all 3 units (core logic → API → UI)
- ✅ **Core-only stories** (3, 4, 5) are contained within Unit 1
- ✅ **UI-heavy stories** (6, 7) span Unit 2 (API) and Unit 3 (UI)

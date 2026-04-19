# Unit of Work Plan

## Context
FraudShield is a single-service monolith (FastAPI + Streamlit). The system will be decomposed into **logical modules** (not independently deployable microservices), where each module groups related stories and components for focused development and testing.

## Unit Planning Checklist
- [ ] Generate unit-of-work.md with unit definitions and responsibilities
- [ ] Generate unit-of-work-dependency.md with dependency matrix
- [ ] Generate unit-of-work-story-map.md mapping stories to units
- [ ] Document code organization strategy in unit-of-work.md
- [ ] Validate unit boundaries and dependencies
- [ ] Ensure all stories are assigned to units

## Proposed Decomposition

Based on the Application Design artifacts, the system naturally decomposes into **4 logical units of work**, each representing a development milestone:

| Unit | Name | Components Covered | Stories Covered |
|---|---|---|---|
| **Unit 1** | Core Data & Storage | Database Access Layer, Synthetic Data Generator, SQLite schema | Story 1 (Generate Data), Story 2 (Configure Rules) |
| **Unit 2** | Fraud Detection Engine | Rule-Based Fraud Engine, Weighted Risk Scorer | Story 3 (Weighted Risk Score) |
| **Unit 3** | AI Integration | Gemini AI Analyzer (with 3-retry) | Story 4 (AI Explanation), Story 5 (Resilient AI) |
| **Unit 4** | Dashboard & API | FastAPI Router, Streamlit Pages (Dashboard, Analytics, Config, Generate) | Story 6 (Flagged Table), Story 7 (Risk Trends) |

## Clarification Questions

### Question 1
Do you agree with the 4-unit decomposition above, or would you prefer a different grouping?
A) Agree with 4 units as proposed (Data → Engine → AI → Dashboard)
B) Prefer 3 units (merge AI Integration into Fraud Engine)
C) Prefer 5 units (split Dashboard frontend and FastAPI backend)
D) Other (please describe after [Answer]: tag below)

[Answer]:  B

### Question 2
What development order should the units follow?
A) Sequential (Unit 1 → 2 → 3 → 4, each fully complete before starting next)
B) Foundation-first (Unit 1 first, then Units 2 & 3 in parallel, then Unit 4)
C) Other (please describe after [Answer]: tag below)

[Answer]: C core engine --> api gateway -->dashboard(bottom p build api first tehn api then ui)
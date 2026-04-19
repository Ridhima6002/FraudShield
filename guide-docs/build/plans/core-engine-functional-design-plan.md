# Functional Design Plan — Unit 1: Core Engine

## Scope
Define detailed business logic, domain entities, and business rules for:
- Database Access Layer + SQLite Schema
- Synthetic Data Generator
- Rule-Based Fraud Engine
- Weighted Risk Scorer
- Gemini AI Analyzer

## Design Checklist
- [ ] Generate business-logic-model.md with algorithms and data flows
- [ ] Generate domain-entities.md with entity definitions and relationships
- [ ] Generate business-rules.md with validation logic and constraints

## Clarification Questions

### Question 1
For the **Weighted Risk Scoring** algorithm, what weights should each rule carry by default?
A) Equal weights (each rule = 20% of total score)
B) Tiered weights (e.g., High-Value=30%, Velocity=25%, Geo=20%, Hours=15%, Merchant=10%)
C) Other distribution (please specify after [Answer]: tag)

[Answer]: B

### Question 2
What **risk score threshold** should trigger Gemini AI analysis?
A) Score >= 50 (moderate and above)
B) Score >= 70 (high risk only)
C) Score >= 40 (cast a wider net)
D) Other (please specify after [Answer]: tag)

[Answer]: B

### Question 3
For the **Synthetic Data Generator**, what approximate ratio of suspicious vs normal transactions should be generated?
A) 80% normal / 20% suspicious
B) 70% normal / 30% suspicious
C) 90% normal / 10% suspicious
D) Other (please specify after [Answer]: tag)

[Answer]: A

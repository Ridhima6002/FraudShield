# Requirements Clarification Questions

Please answer the following questions to help clarify the requirements for FraudShield.

## Question 1
When should the synthetic transaction dataset (1,000 transactions) be generated?

A) Automatically when the FastAPI backend server starts
B) Via a dedicated "Generate Data" button on the Streamlit dashboard
C) Through an external script run manually before starting the app
D) Other (please describe after [Answer]: tag below)

[Answer]: Via a dedicated "Generate Data" button on the Streamlit dashboard

## Question 2
For the "Merchant category mismatch" rule, what does the transaction mismatch against?

A) The user's historical transaction behavior/profile
B) The typical merchant category for that specific time of day
C) Disallowed combinations of merchant categories
D) Other (please describe after [Answer]: tag below)

[Answer]: The user's historical transaction behavior/profile

## Question 3
How should the configuration for rule thresholds (e.g., High Value amount, Velocity time window) be managed?

A) Hardcoded in a configuration file (e.g., config.py or .env)
B) Stored in SQLite and editable via the Streamlit dashboard
C) Static dictionary in the core logic
D) Other (please describe after [Answer]: tag below)

[Answer]: Stored in SQLite and editable via the Streamlit dashboard

## Question 4
What should be the behavior if the Gemini API rate limits are hit or the service is unavailable?

A) Fail the transaction and display an error
B) Flag as "Analysis Pending" and fallback to rule-based score only
C) Retry up to 3 times before falling back to rule-based score
D) Other (please describe after [Answer]: tag below)

[Answer]: Retry up to 3 times before falling back to rule-based score

# User Stories

## Approach: User Journey-Based

### Journey Stage 1: Data Initialization & Setup

**Story 1: Generate Synthetic Data**
As Maya, I want to trigger the generation of a synthetic dataset of 1,000 localized transactions (INR) via the dashboard so that we have realistic baseline data covering both normal and suspicious categories to analyze immediately.
- **Acceptance Criteria (BDD)**:
  - **Given** the system is running and the database is connected
  - **When** I click the "Generate Data" functionality on the Streamlit dashboard
  - **Then** exactly 1,000 diverse transaction records natively formatting the values in ₹ should be generated and stored in SQLite.

**Story 2: Configure Rule Engine Thresholds**
As Maya, I want to modify rule thresholds directly via the Streamlit dashboard (e.g., set the "High-Value" threshold amount) so that the engine can adapt to varying definitions of risk without requiring a code redeploy.
- **Acceptance Criteria (BDD)**:
  - **Given** the configuration interface is loaded 
  - **When** I update a threshold parameter and save
  - **Then** the new threshold is persisted in SQLite and applied dynamically to all subsequent rule-engine executions.

### Journey Stage 2: Automated Risk Analysis Pipeline

**Story 3: Calculate Weighted Risk Score**
As Maya, I want the system to process incoming transactions against multiple rule checks (Velocity, Hours, Geography, Merchant mismatch) and produce a cohesive weighted risk score so that I can easily gauge relative threat levels across thousands of events.
- **Acceptance Criteria (BDD)**:
  - **Given** a new transaction is processed
  - **When** the rule engine evaluates the transaction attributes
  - **Then** the rule weights appropriately combine into a standardized metric out of 100.

**Story 4: AI Context and Explanation Generation**
As Maya, I want transactions specifically flagged above a severity risk score to route to the Gemini API for pattern analysis so that I can read natural-language insights detailing *why* the activity is suspicious.
- **Acceptance Criteria (BDD)**:
  - **Given** a transaction exceeds the predefined risk threshold
  - **When** the backend parses context to the Gemini API
  - **Then** a localized narrative explanation of the risk elements is gracefully returned and mapped to the dashboard alert details panel.

**Story 5: Resilient AI Connectivity**
As Maya, I want the Gemini API calls to feature an automatic 3-retry block so that temporary API timeouts or rate limits do not cause the entire analysis dashboard to crash or hang indefinitely.
- **Acceptance Criteria (BDD)**:
  - **Given** the backend makes a request to the Gemini API
  - **When** the API responds with a network or rate limit failure
  - **Then** the system automatically retries the call up to 3 times before falling back cleanly to use just the rule-based risk score with an "Analysis Pending/Unavailable" label.

### Journey Stage 3: Dashboard Investigation & Analytics

**Story 6: View Flagged Transactions Table**
As Maya, I want to see an interactive table of transactions color-coded by their risk severity so that I can immediately triage the highest-risk threats intuitively.
- **Acceptance Criteria (BDD)**:
  - **Given** I navigate to the transaction investigation UI
  - **When** the dataset table loads
  - **Then** transactions are visually styled on a spectrum based directly on their 0-100 risk score bands.

**Story 7: Analyze Overall Risk Trends**
As Maya, I want to view analytical charts detailing fraud vectors (trends over time, specific impacted groups, distribution of severity) so that I can understand holistic attack patterns targeting our merchant ecosystem.
- **Acceptance Criteria (BDD)**:
  - **Given** historical transaction scores exist in the system backend
  - **When** I view the analytics dashboard view
  - **Then** aggregate metrics, charts, and top flagged entities are actively summarizing the database patterns.

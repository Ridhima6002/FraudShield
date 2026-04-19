# Unified Command Center Layout - Unit 3 Dashboard

Blueprint for the monolithic, high-octane FraudShield Analyst Dashboard.

## Visual Hierarchy

### 1. Global Navigation & Status (Top Bar)
- **Brand**: "FraudShield Operations Control".
- **Connectivity**: Service status pills (Core, Gateway, AI).
- **Time Context**: Real-time clock and "Last Analysis" timestamp.

### 2. Strategic KPI Matrix (Hero Row)
- **Metrics**: 4 Large Metrics cards using Glassmorphism 2.0.
    - Total Volume | Flagged TXNs | Avg Risk Score (Gauge) | System Latency.

### 3. Intelligence & Simulation (Sidebar)
- **Rule Strategy**: Collapsible section to adjust "Weights" and "Thresholds".
- **Simulators**: Numeric input for generation and "Run AI Analysis" call-to-action.
- **Filters**: Persistent filter toggles for the ledger.

### 4. Direct View (Main Body - Left)
- **Transaction Ledger**: The core scrollable table.
- **Visual Feedback**: Row highlighting for "Critical" flags.

### 5. Research & Explainability (Main Body - Right / Drawer)
- **Gemini Insight**: A dedicated column or expandable "drawer" that populates when a transaction is clicked.
- **Pattern Visualization**: Small category-specific radar charts or breakdown visuals for the selected user.

### 6. Macro Analytics (Bottom Row / Tab)
- **Trend Charts**: Area charts for time-series fraud detection.
- **Category Breakdown**: Horizontal bar charts for merchant risk.

## Navigation Philosophy
- **"One-Stop Shop"**: Eliminates page reloads, providing a faster "Time-to-Action" for fraud analysts.

# Dashboard Design System - Unit 3 Dashboard

Definition of the "Rich Aesthetics" for the FraudShield Dashboard, ensuring a premium-feel UI as per Google Agentic Coding standards.

## Color Palette (Dark Mode Optimized)

| Token | HSL / Hex | Usage |
| :--- | :--- | :--- |
| **Primary** | `#1E88E5` | Nav icons, Primary buttons, Headers. |
| **Secondary** | `#263238` | Card backgrounds, Sidebar. |
| **Accent (Low Risk)** | `#43A047` | Band: Low, Indicators of safety. |
| **Accent (Med Risk)** | `#FB8C00` | Band: Medium, Warning states. |
| **Accent (High Risk)** | `#E53935` | Band: High, Danger alerts. |
| **Accent (Critical)**| `#8E24AA` | Band: Critical, Gemini AI flags. |

## UI Component Tokens

### Metric Cards (Glassmorphism)
- **Styling**: `backdrop-filter: blur(10px);`, white-alpha-0.1 background, thin 1px border.
- **Micro-animations**: Subtle hover lift and glow effect.

### Premium Charts (Plotly Engine)
- **Risk Gauge**: A multi-colored gauge (Green-Yellow-Red-Purple) for Average Risk Score.
- **Time-Series Area**: Fraud rate trends with shaded confidence intervals.
- **Heatmaps**: Visualizing geographic risk hotspots using Plotly density maps.
- **Category Tree-Map**: Hierarchical view of merchant category fraud volume.

### Transaction Table
- **Framework**: `st.dataframe` or `st.data_editor`.
- **Formatting**:
    - **Currency**: INR (₹) formatting.
    - **Pills**: Use colored pills for Risk Bands (Green for Low, Purple for Critical).
    - **Pagination**: 25 records per page.

### AI Explanation Cards
- **Styling**: Glassmorphism effect (semi-transparent background).
- **Icons**: Robot icon for Gemini-generated insights.
- **Sectioning**: Pattern Explanation | Remediation | Confidence Score.

## Custom CSS Layer
A centralized `CSS_STANDARDS` constant will be injected into each page to handle:
- Google Fonts (Inter/Roboto).
- Sidebar styling.
- Custom metric-delta colors.

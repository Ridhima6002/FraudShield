"""
FraudShield - Unified Intelligence Command Center v6
Merging v5 Inline Expandable Ledger with v4 Premium Navigation & Layout.
"""
import streamlit as st
import pandas as pd
import time

from mock_data import (
    generate_mock_transactions,
    generate_mock_analytics,
    generate_mock_rules,
)
import charts

# ═══════════════════════════════════════════════════════
# 1. PAGE CONFIG & STATE
# ═══════════════════════════════════════════════════════
st.set_page_config(
    page_title="FraudShield AI Hub",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "theme" not in st.session_state: st.session_state.theme = "Dark"
if "txns" not in st.session_state: st.session_state.txns = generate_mock_transactions(150)
if "expanded_id" not in st.session_state: st.session_state.expanded_id = None
if "rules" not in st.session_state: st.session_state.rules = generate_mock_rules()

_dark = st.session_state.theme == "Dark"
analytics = generate_mock_analytics(st.session_state.txns)

# ═══════════════════════════════════════════════════════
# 2. DESIGN SYSTEM (PREMIUM MERGE)
# ═══════════════════════════════════════════════════════
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap');

html {{ scroll-behavior: smooth; }}

:root {{
    --bg: {"#09090b" if _dark else "#f8fafc"};
    --card: {"rgba(24,24,27,0.9)" if _dark else "#ffffff"};
    --border: {"rgba(255,255,255,0.06)" if _dark else "#f1f5f9"};
    --txt: {"#e4e4e7" if _dark else "#1e293b"};
    --txt2: {"#a1a1aa" if _dark else "#64748b"};
    --accent: #3b82f6;
    --row-selected: {"rgba(59,130,246,0.08)" if _dark else "#eff6ff"};
}}

html, body, [data-testid="stAppViewContainer"], .stMarkdown, p, span, h1, h2, h3, div {{
    font-family: 'Inter', sans-serif !important;
    color: var(--txt) ;
}}
.stApp {{ background: var(--bg) !important; }}
header {{ visibility: hidden; }}

/* ── ULTRA-SLIM UTILITY STRIP SIDEBAR ── */
[data-testid="stSidebar"] {{
    width: 68px !important;
    min-width: 68px !important;
    max-width: 68px !important;
    background: {"#0f0f12" if _dark else "#ffffff"} !important;
    border-right: 1px solid var(--border) !important;
    padding-top: 15px;
}}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {{
    padding: 0 !important;
    gap: 0 !important;
    align-items: center !important;
}}
[data-testid="stSidebarNav"] {{ display: none; }}

/* ICON BUTTONS IN STRIP */
.stButton>button {{
    border: none !important;
    background: transparent !important;
    padding: 16px 0 !important;
    width: 100% !important;
    font-size: 1.25rem !important;
    color: var(--txt2) !important;
    transition: 0.2s !important;
    border-radius: 0 !important;
}}
.stButton>button:hover {{
    color: #8b5cf6 !important; /* Soft Purple */
    transform: none !important;
}}

/* ACTIVE STATE ACCENT (The purple bar from the image) */
.active-item-strip {{
    position: absolute;
    left: 0;
    width: 4px;
    height: 24px;
    background: #8b5cf6;
    border-radius: 0 4px 4px 0;
    margin-top: 15px;
}}
.active-bg {{
    background: {"rgba(139, 92, 246, 0.1)" if _dark else "#f5f3ff"} !important;
    border-radius: 10px !important;
    width: 42px !important;
    height: 42px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    margin: 5px 0 !important;
}}

/* STICKY NAVBAR */
div[data-testid="stHorizontalBlock"]:has(#nav-anchor) {{
    position: fixed !important; top: 0 !important; left: 0 !important; right: 0 !important;
    width: 100vw !important; height: 68px !important; z-index: 999999 !important; 
    background: {"rgba(9, 9, 11, 0.8)" if _dark else "rgba(255, 255, 255, 0.9)"};
    backdrop-filter: blur(20px); border-bottom: 1px solid var(--border);
    padding: 0 32px !important; padding-left: 90px !important; display: flex !important; align-items: center !important;
}}
div[data-testid="block-container"] {{ padding-top: 80px !important; padding-left: 100px !important; }}

.nav-links {{ display: flex; gap: 8px; }}
.nav-links a {{ 
    padding: 6px 16px; border-radius: 20px; font-size: .85rem; font-weight: 500; 
    color: var(--txt2); text-decoration: none !important; transition: 0.2s;
}}
.nav-links a:hover {{ background: var(--border); color: var(--txt); }}

/* SECTION HEADINGS */
.sec-title {{
    font-size: 0.85rem; font-weight: 800; color: var(--txt2); text-transform: uppercase; 
    letter-spacing: 1.5px; margin: 40px 0 16px 0; display: flex; align-items: center; gap: 10px;
    border-left: 4px solid var(--accent); padding-left: 12px;
}}

/* LEDGER UI */
.ledger-row {{
    background: var(--card); border: 1px solid var(--border); padding: 14px 24px;
    transition: all 0.2s ease; cursor: pointer; border-radius: 8px; margin-bottom: 4px;
}}
.ledger-row:hover {{ transform: translateY(-1px); box-shadow: 0 4px 12px rgba(0,0,0,0.05); }}

.ai-expander-panel {{
    background: var(--row-selected); border: 1px solid var(--border); border-top: none;
    margin-top: -6px; padding: 24px 48px; border-radius: 0 0 12px 12px;
    animation: slideDown 0.3s ease-out; margin-bottom: 12px;
}}
@keyframes slideDown {{
    from {{ opacity: 0; transform: translateY(-10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

.risk-bar-container {{ background: {"rgba(255,255,255,0.05)" if _dark else "#f1f5f9"}; height: 6px; width: 100%; border-radius: 10px; overflow: hidden; }}
.risk-bar-fill {{ height: 100%; border-radius: 10px; }}

.status-badge {{ padding: 4px 10px; border-radius: 20px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; }}
.badge-alert {{ background: #fee2e2; color: #ef4444; }}
.badge-safe {{ background: #dcfce7; color: #10b981; }}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# 3. SIDEBAR (PERSISTENT COMMAND)
# ═══════════════════════════════════════════════════════
def _toggle_theme():
    st.session_state.theme = "Light" if st.session_state.theme == "Dark" else "Dark"

with st.sidebar:
    # Top LOGO (The circular high-end cog)
    st.markdown("<div style='text-align:center; margin:10px 0 35px 0; font-size:2.2rem; color:var(--txt);'>⚙️</div>", unsafe_allow_html=True)
    
    # Active HOME (With Purple Bar and Background)
    st.markdown('<div class="active-item-strip"></div>', unsafe_allow_html=True)
    st.markdown('<div class="active-bg">🏠</div>', unsafe_allow_html=True)
    
    # Utility Actions
    st.button("🗨️", help="Fraud Chatbot Support")
    st.button("🕒", help="Investigation History")
    st.button("🤖", help="AI Model Tuning")
    st.button("📁", help="Evidence Folders")
    st.button("🕸️", help="Network Graph")
    st.button("🗄️", help="Central Database")

    st.markdown("<div style='margin-top:240px;'></div>", unsafe_allow_html=True)
    
    # BOTTOM Profile
    st.markdown("<div style='text-align:center; font-size:1.3rem; color:var(--txt2);'>👤</div>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# 4. STICKY NAVBAR
# ═══════════════════════════════════════════════════════
nav1, nav2, nav3 = st.columns([1.5, 2, 1.2], vertical_alignment="center")
with nav1:
    st.markdown("<div id='nav-anchor'></div>", unsafe_allow_html=True)
    st.markdown("""<div style="font-weight:800; font-size:1.3rem;">🛡️ FraudShield</div>""", unsafe_allow_html=True)
with nav2:
    st.markdown("""<div class="nav-links">
        <a href="#nav-anchor">Dashboard</a>
        <a href="#analytics">Analytics</a>
        <a href="#transactions">Transactions</a>
    </div>""", unsafe_allow_html=True)
with nav3:
    nc1, nc2, nc3 = st.columns([1,1,1])
    with nc1: st.markdown("● LIVE", unsafe_allow_html=True)
    with nc2: st.toggle("🌓", value=_dark, on_change=_toggle_theme, key="t_toggle")
    with nc3: st.markdown("**AS**", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# 5. MAIN HUB
# ═══════════════════════════════════════════════════════

# ── ANALYTICS ──
st.markdown("<div id='analytics'></div>", unsafe_allow_html=True)
st.markdown('<p class="sec-title">Operational Intel</p>', unsafe_allow_html=True)
ch1, ch2, ch3 = st.columns([1.5, 1, 1])
with ch1: st.plotly_chart(charts.line_transactions_over_time(analytics["fraud_trend"], st.session_state.theme), use_container_width=True)
with ch2: st.plotly_chart(charts.pie_risk_distribution(analytics["risk_distribution"], st.session_state.theme), use_container_width=True)
with ch3: st.plotly_chart(charts.gauge_risk_score(analytics["average_risk_score"], st.session_state.theme), use_container_width=True)

# ── TRANSACTIONS (EXPANDABLE LEDGER) ──
st.markdown("<div id='transactions'></div>", unsafe_allow_html=True)
st.markdown('<p class="sec-title">Intelligence Ledger</p>', unsafe_allow_html=True)

# Filters
f1, f2, f3 = st.columns([2, 2, 3])
with f1: risk_filter = st.multiselect("Risk Score", ["Low", "Medium", "High", "Critical"])
with f2: method_filter = st.multiselect("Method", ["UPI", "Credit Card", "Debit Card", "ATM"])
with f3: search = st.text_input("Merchant/Location Search", placeholder="e.g. Mumbai...")

df = pd.DataFrame(st.session_state.txns)
if risk_filter: df = df[df["risk_band"].isin(risk_filter)]
if method_filter: df = df[df["method"].isin(method_filter)]
if search: df = df[df["merchant_name"].str.contains(search, case=False) | df["city"].str.contains(search, case=False)]

st.markdown(f"##### Showing **{len(df)}** transactions")

# Header
h_cols = st.columns([0.4, 2, 1.5, 1.5, 1.5, 1.5, 1.5])
headers = ["", "Merchant", "Category", "Amount", "Risk Score", "Status", "Location & Method"]
for col, text in zip(h_cols, headers): col.markdown(f"<div style='font-size:0.7rem; font-weight:800; color:var(--txt2); text-transform:uppercase;'>{text}</div>", unsafe_allow_html=True)

# Ledger Loop
for _, txn in df.head(40).iterrows():
    expanded = st.session_state.expanded_id == txn["id"]
    chevron = "▼" if expanded else "▶"
    
    with st.container():
        r_cols = st.columns([0.4, 2, 1.5, 1.5, 1.5, 1.5, 1.5])
        if r_cols[0].button(chevron, key=f"ex_{txn['id']}"):
            st.session_state.expanded_id = None if expanded else txn["id"]
            st.rerun()
        
        r_cols[1].markdown(f"**{txn['merchant_name']}**")
        r_cols[2].caption(txn['merchant_category'])
        r_cols[3].markdown(f"**₹{txn['amount']:,}**")
        
        # Risk Bar
        bar_color = "#10b981" if txn['risk_score'] < 30 else "#f59e0b" if txn['risk_score'] < 70 else "#ef4444"
        r_cols[4].markdown(f"""<div class="risk-bar-container"><div class="risk-bar-fill" style="width:{txn['risk_score']}%; background:{bar_color};"></div></div><div style="font-size:0.7rem; margin-top:2px;">{txn['risk_score']}/100</div>""", unsafe_allow_html=True)
        
        # Status
        st_cls = "badge-alert" if txn['status'] == "Alert Triggered" else "badge-safe"
        r_cols[5].markdown(f"<span class='status-badge {st_cls}'>{txn['status']}</span>", unsafe_allow_html=True)
        r_cols[6].markdown(f"<span style='font-size:.85rem'>{txn['city']} &middot; {txn['method']}</span>", unsafe_allow_html=True)
        
        if expanded:
            st.markdown(f"""
            <div class="ai-expander-panel">
                <div style="font-weight:800; color:var(--accent); font-size:0.8rem; margin-bottom:12px; text-transform:uppercase;">🧠 AI Neural Analysis</div>
                <div style="display:flex; gap:40px;">
                    <div style="flex:2;">
                        <p style="font-size:.85rem"><b>Flagging Detail:</b> {txn['ai_explanation']}</p>
                        <p style="font-size:.85rem"><b>Behavioral Insight:</b> Anomaly detected in transaction velocity & geolocation deviation.</p>
                    </div>
                    <div style="flex:1; border-left: 1px solid var(--border); padding-left:24px;">
                        <div style="font-size:.7rem; font-weight:800; color:var(--txt2);">CONFIDENCE</div>
                        <div style="font-size:1.4rem; font-weight:800; color:var(--accent);">{max(70, txn['risk_score']+10)}%</div>
                        <div style="margin-top:12px; font-size:.7rem; font-weight:800; color:var(--txt2);">ACTION</div>
                        <div style="margin-top:4px;"><span class="status-badge" style="background:{"#fee2e2" if txn['risk_score'] > 60 else "#eff6ff"}; color:{"#ef4444" if txn['risk_score'] > 60 else "#3b82f6"};">{"Manual Review" if txn['risk_score'] > 60 else "Auto-Approved"}</span></div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

st.divider()
st.caption("FraudShield Enterprise v6.0 | Unified Intelligence")

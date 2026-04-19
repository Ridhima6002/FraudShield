"""
FraudShield Visual Engine v3
Softer gradients, reduced gridlines, premium glow effects.
"""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import List, Dict, Optional


def _layout(theme: str):
    """Common layout — softer, cleaner."""
    dark = theme == "Dark"
    return {
        "template": "plotly_dark" if dark else "plotly_white",
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {"color": "#E2E8F0" if dark else "#334155", "family": "DM Sans, sans-serif", "size": 12},
        "margin": dict(l=10, r=10, t=40, b=10),
    }


def line_transactions_over_time(trend_data: List[Dict], theme: str = "Dark") -> Optional[go.Figure]:
    if not trend_data:
        return None
    df = pd.DataFrame(trend_data)
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["date"], y=df["total"], mode="lines+markers",
        name="Total Txns",
        line=dict(color="#38BDF8", width=2.5, shape="spline"),
        marker=dict(size=5, color="#38BDF8", line=dict(width=1, color="rgba(56,189,248,0.4)")),
        fill="tozeroy",
        fillcolor="rgba(56, 189, 248, 0.08)"
    ))

    fig.add_trace(go.Scatter(
        x=df["date"], y=df["fraud_rate"], mode="lines+markers",
        name="Fraud Rate %",
        line=dict(color="#f87171", width=2, dash="dot"),
        marker=dict(size=4, color="#f87171"),
        yaxis="y2"
    ))

    fig.update_layout(
        **_layout(theme),
        title=dict(text="Transactions Over Time", font=dict(size=14)),
        height=260,
        yaxis=dict(title=None, showgrid=True, gridcolor="rgba(255,255,255,0.04)", zeroline=False),
        yaxis2=dict(title=None, overlaying="y", side="right", showgrid=False, range=[0, 100]),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=10)),
        hovermode="x unified"
    )
    return fig


def pie_risk_distribution(dist_data: List[Dict], theme: str = "Dark") -> Optional[go.Figure]:
    if not dist_data:
        return None
    df = pd.DataFrame(dist_data)
    colors = {"Low": "#4ade80", "Medium": "#facc15", "High": "#fb923c", "Critical": "#f87171"}
    color_list = [colors.get(b, "#888") for b in df["band"]]

    fig = go.Figure(go.Pie(
        labels=df["band"], values=df["count"],
        hole=0.6,
        marker=dict(colors=color_list, line=dict(color="rgba(0,0,0,0.15)", width=1.5)),
        textinfo="label+percent",
        textfont=dict(size=10),
        hoverinfo="label+value+percent"
    ))
    fig.update_layout(
        **_layout(theme),
        title=dict(text="Risk Distribution", font=dict(size=14)),
        height=260,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5, font=dict(size=10)),
    )
    return fig


def bar_category_breakdown(cat_data: List[Dict], theme: str = "Dark") -> Optional[go.Figure]:
    if not cat_data:
        return None
    df = pd.DataFrame(cat_data).sort_values("total_count", ascending=True)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["category"], x=df["total_count"],
        orientation="h", name="Total",
        marker=dict(color="rgba(56,189,248,0.6)", cornerradius=6,
                     line=dict(color="rgba(56,189,248,0.3)", width=1)),
    ))
    fig.add_trace(go.Bar(
        y=df["category"], x=df["flagged_count"],
        orientation="h", name="Flagged",
        marker=dict(color="rgba(248,113,113,0.7)", cornerradius=6),
    ))

    fig.update_layout(
        **_layout(theme),
        title=dict(text="Transactions by Category", font=dict(size=14)),
        barmode="overlay",
        height=280,
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.04)", zeroline=False),
        yaxis=dict(showgrid=False),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=10)),
    )
    return fig


def gauge_risk_score(score: float, theme: str = "Dark") -> go.Figure:
    cfg = _layout(theme)
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": "Avg Risk Score", "font": {"size": 14}},
        number={"font": {"color": cfg["font"]["color"], "size": 28}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "rgba(255,255,255,0.15)", "dtick": 25},
            "bar": {"color": "#38BDF8", "thickness": 0.7},
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 30],  "color": "rgba(74,222,128,0.15)"},
                {"range": [30, 60], "color": "rgba(250,204,21,0.12)"},
                {"range": [60, 80], "color": "rgba(251,146,60,0.12)"},
                {"range": [80, 100],"color": "rgba(248,113,113,0.12)"},
            ],
        }
    ))
    cfg["margin"] = dict(l=20, r=20, t=45, b=10)
    fig.update_layout(**cfg, height=220)
    return fig

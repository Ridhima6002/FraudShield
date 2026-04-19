"""
FraudShield Mock Data Engine
Provides realistic banking transaction data for UI development.
Falls back to this when the API Gateway is unavailable.
"""
import random
import datetime

def _random_date(start_days_ago=30):
    d = datetime.datetime.now() - datetime.timedelta(days=random.randint(0, start_days_ago),
                                                      hours=random.randint(0, 23),
                                                      minutes=random.randint(0, 59))
    return d.strftime("%Y-%m-%d %H:%M:%S")

MERCHANTS = [
    ("Flipkart Online", "E-Commerce"),
    ("Amazon India", "E-Commerce"),
    ("IRCTC Rail", "Travel"),
    ("Swiggy Delivery", "Food & Dining"),
    ("PhonePe Transfer", "Peer Transfer"),
    ("ATM - SBI Andheri", "ATM Withdrawal"),
    ("PVR Cinemas", "Entertainment"),
    ("Apollo Pharmacy", "Healthcare"),
    ("Reliance Digital", "Electronics"),
    ("HDFC Credit Card Bill", "Card Payment"),
    ("Zomato Gold", "Food & Dining"),
    ("MakeMyTrip", "Travel"),
    ("BigBasket Grocery", "Grocery"),
    ("Uber Rides", "Transport"),
    ("Paytm Wallet", "Peer Transfer"),
]

METHODS = ["UPI", "Credit Card", "Debit Card", "ATM", "Net Banking", "Wire Transfer"]
CITIES = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Hyderabad", "Kolkata", "Pune", "Ahmedabad"]

AI_EXPLANATIONS = [
    "Unusual transaction velocity detected - 5 transactions in 3 minutes",
    "Geographic anomaly: Transaction originated 800km from last known location",
    "Amount exceeds 3x the user's historical average for this category",
    "First-time merchant interaction at high-risk terminal",
    "Late-night transaction pattern inconsistent with user profile",
    "Multiple failed PIN attempts before successful authorization",
    "Card-not-present transaction from unregistered device",
    "Suspicious round-amount pattern typical of money laundering",
    "Transaction from a blacklisted merchant category code",
    "Rapid succession of small transactions (structuring pattern)",
    "Cross-border transaction from sanctioned region",
    "Normal transaction - matches established spending pattern",
    "Consistent with recurring bill payment schedule",
    "Low-value grocery purchase at verified merchant",
    "Standard UPI transfer within trusted contact network",
]

def generate_mock_transactions(count=180):
    """Generate realistic mock banking transactions."""
    txns = []
    for i in range(count):
        merchant, category = random.choice(MERCHANTS)
        risk_score = random.choices(
            [random.randint(0, 30), random.randint(31, 60), random.randint(61, 80), random.randint(81, 100)],
            weights=[50, 25, 15, 10]
        )[0]

        if risk_score <= 30:
            band, status = "Low", "Normal"
            explanation = random.choice(AI_EXPLANATIONS[11:])
        elif risk_score <= 60:
            band, status = "Medium", "Normal"
            explanation = random.choice(AI_EXPLANATIONS[6:11])
        elif risk_score <= 80:
            band, status = "High", "Alert Triggered"
            explanation = random.choice(AI_EXPLANATIONS[3:8])
        else:
            band, status = "Critical", "Alert Triggered"
            explanation = random.choice(AI_EXPLANATIONS[:5])

        txns.append({
            "id": f"#1{3500 + i}",
            "date": _random_date(),
            "merchant_name": merchant,
            "merchant_category": category,
            "city": random.choice(CITIES),
            "method": random.choice(METHODS),
            "amount": round(random.uniform(50, 150000), 2),
            "risk_score": risk_score,
            "risk_band": band,
            "status": status,
            "ai_explanation": explanation,
        })
    return sorted(txns, key=lambda x: x["date"], reverse=True)


def generate_mock_analytics(txns):
    """Derive analytics summary from mock transactions."""
    total = len(txns)
    flagged = sum(1 for t in txns if t["status"] == "Alert Triggered")
    critical = sum(1 for t in txns if t["risk_band"] == "Critical")
    avg_risk = sum(t["risk_score"] for t in txns) / total if total else 0

    # Trend data (last 14 days)
    from collections import Counter
    day_counts = Counter()
    day_flagged = Counter()
    for t in txns:
        day = t["date"][:10]
        day_counts[day] += 1
        if t["status"] == "Alert Triggered":
            day_flagged[day] += 1

    trend = []
    for day in sorted(day_counts.keys()):
        rate = (day_flagged[day] / day_counts[day] * 100) if day_counts[day] else 0
        trend.append({"date": day, "fraud_rate": round(rate, 1), "total": day_counts[day]})

    # Risk distribution
    band_counts = Counter(t["risk_band"] for t in txns)
    risk_dist = [{"band": b, "count": band_counts.get(b, 0)} for b in ["Low", "Medium", "High", "Critical"]]

    # Category breakdown
    cat_counts = Counter(t["merchant_category"] for t in txns)
    cat_flagged = Counter(t["merchant_category"] for t in txns if t["status"] == "Alert Triggered")
    category_breakdown = [
        {"category": cat, "total_count": cnt, "flagged_count": cat_flagged.get(cat, 0)}
        for cat, cnt in cat_counts.most_common()
    ]

    return {
        "total_transactions": total,
        "flagged_transactions": flagged,
        "critical_count": critical,
        "average_risk_score": round(avg_risk, 1),
        "detection_rate": round(flagged / total * 100, 1) if total else 0,
        "fraud_trend": trend,
        "risk_distribution": risk_dist,
        "category_breakdown": category_breakdown,
    }


def generate_mock_rules():
    """Return a set of realistic fraud detection rules."""
    return [
        {"rule_id": "R001", "rule_name": "High Value Transaction", "description": "Flag transactions exceeding threshold amount", "threshold": 50000.0, "weight": 0.85, "enabled": True},
        {"rule_id": "R002", "rule_name": "Geographic Anomaly", "description": "Detect transactions from unusual locations", "threshold": 500.0, "weight": 0.90, "enabled": True},
        {"rule_id": "R003", "rule_name": "Velocity Check", "description": "Multiple transactions in rapid succession", "threshold": 5.0, "weight": 0.75, "enabled": True},
        {"rule_id": "R004", "rule_name": "Midnight Activity", "description": "Transactions between 12AM-5AM local time", "threshold": 0.0, "weight": 0.60, "enabled": True},
        {"rule_id": "R005", "rule_name": "New Merchant Risk", "description": "First interaction with unknown merchant", "threshold": 1.0, "weight": 0.50, "enabled": False},
    ]


# AI insight responses for the "Ask AI" feature
AI_INSIGHTS = {
    "summary": (
        "**FraudShield AI Weekly Threat Brief:**\n\n"
        "Over the last 7 days, the system processed **180 transactions** across 8 Indian metros. "
        "The AI engine flagged **~34%** of all transactions for elevated risk, with **9 critical alerts** "
        "requiring immediate analyst attention.\n\n"
        "**Top threat vectors identified:**\n"
        "1. Geographic anomalies (ATM withdrawals 800km+ from home location)\n"
        "2. Late-night high-value card-not-present transactions\n"
        "3. Rapid micro-transaction structuring patterns\n\n"
        "The Gemini model confidence across all risk assessments averaged **91.3%**."
    ),
    "risk_explanation": (
        "Transactions are scored on a 0-100 scale using a weighted ensemble of 5 detection rules. "
        "Each rule contributes a partial score based on its configured weight. The final composite score "
        "determines the risk band:\n\n"
        "- **0-30 (Low):** Normal spending behavior\n"
        "- **31-60 (Medium):** Minor deviations detected\n"
        "- **61-80 (High):** Significant anomalies requiring review\n"
        "- **81-100 (Critical):** Immediately escalate to fraud team"
    ),
}

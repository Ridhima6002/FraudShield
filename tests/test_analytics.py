"""
Tests for AnalyticsEngine
"""
import pytest
from datetime import datetime
from core.analytics import AnalyticsEngine
from core.database import DatabaseAccessLayer
from core.models import Transaction


@pytest.fixture
def analytics_engine():
    db = DatabaseAccessLayer(":memory:")
    # Seed test data
    txns = [
        Transaction(id=f"t{i}", user_id=f"u{i%5}", amount=a,
                    amount_display=f"₹{a:,.0f}", merchant_name=m,
                    merchant_category=c, city=city,
                    timestamp=datetime(2026, 4, d, 10, 0, 0), hour=10,
                    risk_score=s, risk_band=b, status="Analyzed")
        for i, (a, m, c, city, d, s, b) in enumerate([
            (5000, "BigBasket", "Groceries", "Mumbai", 1, 10, "Low"),
            (8000, "DMart", "Groceries", "Pune", 1, 15, "Low"),
            (45000, "Croma", "Electronics", "Mumbai", 2, 45, "Medium"),
            (150000, "Tanishq", "Jewelry", "Chennai", 2, 75, "High"),
            (250000, "Malabar Gold", "Jewelry", "Delhi", 3, 90, "Critical"),
            (3000, "Swiggy", "Dining", "Mumbai", 3, 5, "Low"),
            (75000, "Flipkart", "Electronics", "Bangalore", 4, 55, "Medium"),
            (500000, "Senco Gold", "Jewelry", "Kolkata", 4, 95, "Critical"),
            (2000, "Zomato", "Dining", "Pune", 5, 8, "Low"),
            (120000, "Vijay Sales", "Electronics", "Mumbai", 5, 70, "High"),
        ])
    ]
    db.save_transactions(txns)
    return AnalyticsEngine(db)


class TestFraudRateTrend:
    def test_returns_daily_data(self, analytics_engine):
        trend = analytics_engine.get_fraud_rate_trend()
        assert len(trend) > 0
        assert "date" in trend[0]
        assert "fraud_rate" in trend[0]

    def test_fraud_rate_calculation(self, analytics_engine):
        trend = analytics_engine.get_fraud_rate_trend()
        for entry in trend:
            assert 0 <= entry["fraud_rate"] <= 100


class TestCategoryBreakdown:
    def test_returns_categories(self, analytics_engine):
        breakdown = analytics_engine.get_category_breakdown()
        categories = [b["category"] for b in breakdown]
        assert "Jewelry" in categories
        assert "Groceries" in categories

    def test_ordered_by_flagged_count(self, analytics_engine):
        breakdown = analytics_engine.get_category_breakdown()
        counts = [b["flagged_count"] for b in breakdown]
        assert counts == sorted(counts, reverse=True)


class TestRiskDistribution:
    def test_all_bands_present(self, analytics_engine):
        dist = analytics_engine.get_risk_distribution()
        bands = {d["band"] for d in dist}
        assert "Low" in bands
        assert "Critical" in bands

    def test_percentages_sum_to_100(self, analytics_engine):
        dist = analytics_engine.get_risk_distribution()
        total_pct = sum(d["percentage"] for d in dist)
        assert abs(total_pct - 100.0) < 1.0


class TestTopFlaggedMerchants:
    def test_returns_merchants(self, analytics_engine):
        merchants = analytics_engine.get_top_flagged_merchants(top_n=5)
        assert len(merchants) > 0
        assert "merchant_name" in merchants[0]

    def test_ordered_by_flagged_count(self, analytics_engine):
        merchants = analytics_engine.get_top_flagged_merchants()
        counts = [m["flagged_count"] for m in merchants]
        assert counts == sorted(counts, reverse=True)


class TestSummaryStats:
    def test_total_count(self, analytics_engine):
        stats = analytics_engine.get_summary_stats()
        assert stats["total_transactions"] == 10

    def test_flagged_count(self, analytics_engine):
        stats = analytics_engine.get_summary_stats()
        # Medium + High + Critical = 2 + 2 + 2 = 6
        assert stats["flagged_count"] == 6

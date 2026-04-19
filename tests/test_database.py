"""
Tests for DatabaseAccessLayer
"""
import pytest
from datetime import datetime
from core.database import DatabaseAccessLayer, DEFAULT_RULES
from core.models import Transaction, UserProfile, RuleConfig, RuleResult, AIAnalysis


class TestSchemaCreation:
    def test_tables_created(self, db):
        cursor = db.conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = {row[0] for row in cursor.fetchall()}
        assert "transactions" in tables
        assert "user_profiles" in tables
        assert "rule_configs" in tables
        assert "rule_results" in tables
        assert "ai_analyses" in tables


class TestDefaultRuleSeeding:
    def test_default_rules_seeded(self, db):
        rules = db.get_rule_configs()
        assert len(rules) == 5

    def test_default_rule_ids(self, db):
        rules = db.get_rule_configs()
        rule_ids = {r.rule_id for r in rules}
        assert rule_ids == {"high_value", "unusual_hours", "velocity", "geo_anomaly", "merchant_mismatch"}

    def test_weights_sum_to_one(self, db):
        rules = db.get_rule_configs()
        total_weight = sum(r.weight for r in rules)
        assert abs(total_weight - 1.0) < 0.001

    def test_no_duplicate_seeding(self, db):
        db._seed_default_rules()  # Call again
        rules = db.get_rule_configs()
        assert len(rules) == 5


class TestTransactionCRUD:
    def _make_txn(self, **kwargs):
        defaults = dict(
            id="txn-001", user_id="user-001", amount=50000.0,
            amount_display="₹50,000", merchant_name="Amazon",
            merchant_category="Electronics", city="Mumbai",
            timestamp=datetime(2026, 4, 11, 14, 30, 0), hour=14,
            risk_score=0.0, risk_band="Low", status="Pending"
        )
        defaults.update(kwargs)
        return Transaction(**defaults)

    def test_save_and_get(self, db):
        txn = self._make_txn()
        db.save_transactions([txn])
        results = db.get_transactions()
        assert len(results) == 1
        assert results[0].id == "txn-001"

    def test_filter_by_risk_band(self, db):
        db.save_transactions([
            self._make_txn(id="t1", risk_band="Low"),
            self._make_txn(id="t2", risk_band="Critical", risk_score=90),
        ])
        results = db.get_transactions({"risk_band": "Critical"})
        assert len(results) == 1
        assert results[0].id == "t2"

    def test_filter_by_min_score(self, db):
        db.save_transactions([
            self._make_txn(id="t1", risk_score=20),
            self._make_txn(id="t2", risk_score=80),
        ])
        results = db.get_transactions({"min_score": 50})
        assert len(results) == 1
        assert results[0].risk_score == 80

    def test_update_transaction_scores(self, db):
        db.save_transactions([self._make_txn()])
        db.update_transaction_scores("txn-001", 85.0, "Critical", "Analyzed")
        results = db.get_transactions()
        assert results[0].risk_score == 85.0
        assert results[0].risk_band == "Critical"


class TestUserProfileCRUD:
    def test_save_and_get(self, db):
        profile = UserProfile(
            user_id="user-001", name="Priya Sharma",
            usual_cities=["Mumbai", "Pune"],
            usual_categories=["Groceries", "Electronics"]
        )
        db.save_user_profiles([profile])
        result = db.get_user_profile("user-001")
        assert result is not None
        assert result.name == "Priya Sharma"
        assert "Mumbai" in result.usual_cities

    def test_get_nonexistent(self, db):
        result = db.get_user_profile("nonexistent")
        assert result is None


class TestRuleConfigCRUD:
    def test_update_rule(self, db):
        rules = db.get_rule_configs()
        rule = [r for r in rules if r.rule_id == "high_value"][0]
        rule.threshold = 200000.0
        db.update_rule_config("high_value", rule)
        updated = db.get_rule_configs()
        hv = [r for r in updated if r.rule_id == "high_value"][0]
        assert hv.threshold == 200000.0


class TestAnalyticsSummary:
    def test_empty_database(self, db):
        summary = db.get_analytics_summary()
        assert summary["total_transactions"] == 0
        assert summary["flagged_count"] == 0

    def test_with_data(self, db):
        txns = [
            Transaction(
                id=f"t{i}", user_id="u1", amount=1000, merchant_name="M",
                merchant_category="C", city="Mumbai",
                timestamp=datetime(2026, 1, 1), hour=10,
                risk_score=score, risk_band=band, status="Analyzed"
            )
            for i, (score, band) in enumerate([
                (10, "Low"), (20, "Low"), (45, "Medium"),
                (70, "High"), (90, "Critical")
            ])
        ]
        db.save_transactions(txns)
        summary = db.get_analytics_summary()
        assert summary["total_transactions"] == 5
        assert summary["low_count"] == 2
        assert summary["medium_count"] == 1
        assert summary["high_count"] == 1
        assert summary["critical_count"] == 1
        assert summary["flagged_count"] == 3  # Medium + High + Critical

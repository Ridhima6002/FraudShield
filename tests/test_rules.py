"""
Tests for RuleBasedFraudEngine
"""
import pytest
from datetime import datetime, timedelta
from core.rules import RuleBasedFraudEngine
from core.models import Transaction, UserProfile, RuleConfig
from core.database import DatabaseAccessLayer, DEFAULT_RULES


@pytest.fixture
def engine():
    db = DatabaseAccessLayer(":memory:")
    return RuleBasedFraudEngine(db)


import copy

@pytest.fixture
def rules():
    return copy.deepcopy(DEFAULT_RULES)


@pytest.fixture
def profile():
    return UserProfile(
        user_id="u1", name="Test User",
        usual_cities=["Mumbai", "Pune"],
        usual_categories=["Groceries", "Electronics"]
    )


def make_txn(**kwargs):
    defaults = dict(
        id="t1", user_id="u1", amount=5000.0,
        amount_display="₹5,000", merchant_name="TestMerchant",
        merchant_category="Groceries", city="Mumbai",
        timestamp=datetime(2026, 4, 11, 14, 0, 0), hour=14
    )
    defaults.update(kwargs)
    return Transaction(**defaults)


class TestHighValue:
    def test_triggers_above_threshold(self, engine):
        txn = make_txn(amount=200000, amount_display="₹2,00,000")
        triggered, details = engine.check_high_value(txn, 100000)
        assert triggered is True

    def test_no_trigger_below_threshold(self, engine):
        txn = make_txn(amount=50000)
        triggered, details = engine.check_high_value(txn, 100000)
        assert triggered is False


class TestUnusualHours:
    def test_triggers_midnight(self, engine):
        txn = make_txn(hour=2)
        triggered, _ = engine.check_unusual_hours(txn, 0, 5)
        assert triggered is True

    def test_no_trigger_afternoon(self, engine):
        txn = make_txn(hour=14)
        triggered, _ = engine.check_unusual_hours(txn, 0, 5)
        assert triggered is False

    def test_boundary_hour_5(self, engine):
        txn = make_txn(hour=5)
        triggered, _ = engine.check_unusual_hours(txn, 0, 5)
        assert triggered is False  # 5 is NOT in [0, 5)


class TestVelocity:
    def test_triggers_rapid_transactions(self, engine):
        base_time = datetime(2026, 4, 11, 14, 0, 0)
        txn = make_txn(timestamp=base_time)
        recent = [
            make_txn(id=f"r{i}", timestamp=base_time + timedelta(minutes=i))
            for i in range(1, 4)
        ]
        triggered, _ = engine.check_velocity(txn, recent, 3)
        assert triggered is True

    def test_no_trigger_spread_out(self, engine):
        base_time = datetime(2026, 4, 11, 14, 0, 0)
        txn = make_txn(timestamp=base_time)
        recent = [
            make_txn(id="r1", timestamp=base_time + timedelta(hours=2))
        ]
        triggered, _ = engine.check_velocity(txn, recent, 3)
        assert triggered is False


class TestGeoAnomaly:
    def test_triggers_new_city(self, engine):
        txn = make_txn(city="Chennai")
        triggered, _ = engine.check_geo_anomaly(txn, ["Mumbai", "Pune"])
        assert triggered is True

    def test_no_trigger_usual_city(self, engine):
        txn = make_txn(city="Mumbai")
        triggered, _ = engine.check_geo_anomaly(txn, ["Mumbai", "Pune"])
        assert triggered is False

    def test_no_trigger_empty_history(self, engine):
        txn = make_txn(city="Delhi")
        triggered, _ = engine.check_geo_anomaly(txn, [])
        assert triggered is False


class TestMerchantMismatch:
    def test_triggers_unusual_category(self, engine):
        txn = make_txn(merchant_category="Jewelry")
        triggered, _ = engine.check_merchant_mismatch(txn, ["Groceries", "Electronics"])
        assert triggered is True

    def test_no_trigger_usual_category(self, engine):
        txn = make_txn(merchant_category="Groceries")
        triggered, _ = engine.check_merchant_mismatch(txn, ["Groceries", "Electronics"])
        assert triggered is False


class TestEvaluateTransaction:
    def test_all_rules_evaluated(self, engine, rules, profile):
        txn = make_txn()
        results = engine.evaluate_transaction(txn, rules, profile)
        assert len(results) == 5

    def test_disabled_rules_skipped(self, engine, rules, profile):
        rules[0].enabled = False  # Disable high_value
        txn = make_txn()
        results = engine.evaluate_transaction(txn, rules, profile)
        assert len(results) == 4

    def test_clean_transaction_no_triggers(self, engine, rules, profile):
        txn = make_txn()
        results = engine.evaluate_transaction(txn, rules, profile)
        triggered = [r for r in results if r.triggered]
        assert len(triggered) == 0

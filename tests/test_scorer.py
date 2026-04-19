"""
Tests for WeightedRiskScorer
"""
import pytest
from core.scorer import WeightedRiskScorer
from core.models import RuleResult, RuleConfig, RiskBand
from core.database import DEFAULT_RULES


@pytest.fixture
def scorer():
    return WeightedRiskScorer()


import copy

@pytest.fixture
def rules():
    return copy.deepcopy(DEFAULT_RULES)


def make_results(triggered_ids: list) -> list:
    """Helper: create rule results with specific rules triggered."""
    all_ids = ["high_value", "unusual_hours", "velocity", "geo_anomaly", "merchant_mismatch"]
    return [
        RuleResult(transaction_id="t1", rule_id=rid, triggered=(rid in triggered_ids))
        for rid in all_ids
    ]


class TestCalculateScore:
    def test_zero_triggers(self, scorer, rules):
        results = make_results([])
        score = scorer.calculate_score(results, rules)
        assert score == 0.0

    def test_all_triggers(self, scorer, rules):
        results = make_results(["high_value", "unusual_hours", "velocity", "geo_anomaly", "merchant_mismatch"])
        score = scorer.calculate_score(results, rules)
        assert score == 100.0

    def test_single_high_value(self, scorer, rules):
        results = make_results(["high_value"])
        score = scorer.calculate_score(results, rules)
        assert score == 30.0  # weight = 0.30, 100 * 0.30 = 30

    def test_single_velocity(self, scorer, rules):
        results = make_results(["velocity"])
        score = scorer.calculate_score(results, rules)
        assert score == 25.0  # weight = 0.25

    def test_two_rules(self, scorer, rules):
        results = make_results(["high_value", "velocity"])
        score = scorer.calculate_score(results, rules)
        assert score == 55.0  # 30 + 25


class TestNormalize:
    def test_clamp_above_100(self, scorer):
        assert scorer.normalize_score(150.0) == 100

    def test_clamp_below_0(self, scorer):
        assert scorer.normalize_score(-10.0) == 0

    def test_round_to_int(self, scorer):
        assert scorer.normalize_score(45.7) == 46


class TestRiskBand:
    def test_low_band(self, scorer):
        assert scorer.assign_risk_band(0) == "Low"
        assert scorer.assign_risk_band(30) == "Low"

    def test_medium_band(self, scorer):
        assert scorer.assign_risk_band(31) == "Medium"
        assert scorer.assign_risk_band(60) == "Medium"

    def test_high_band(self, scorer):
        assert scorer.assign_risk_band(61) == "High"
        assert scorer.assign_risk_band(80) == "High"

    def test_critical_band(self, scorer):
        assert scorer.assign_risk_band(81) == "Critical"
        assert scorer.assign_risk_band(100) == "Critical"


class TestScoreTransaction:
    def test_full_pipeline(self, scorer, rules):
        results = make_results(["high_value", "velocity", "geo_anomaly"])
        score, band = scorer.score_transaction(results, rules)
        # 30 + 25 + 20 = 75
        assert score == 75
        assert band == "High"

    def test_critical_threshold(self, scorer, rules):
        results = make_results(["high_value", "velocity", "geo_anomaly", "unusual_hours"])
        score, band = scorer.score_transaction(results, rules)
        # 30 + 25 + 20 + 15 = 90
        assert score == 90
        assert band == "Critical"

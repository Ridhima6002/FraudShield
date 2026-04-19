"""
Tests for GeminiAIAnalyzer
"""
import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime
from core.ai_client import GeminiAIAnalyzer
from core.models import Transaction, RuleResult, UserProfile, AnalysisStatus


@pytest.fixture
def analyzer():
    return GeminiAIAnalyzer(api_key="test-key", max_retries=3)


@pytest.fixture
def sample_txn():
    return Transaction(
        id="txn-001", user_id="u1", amount=250000.0,
        amount_display="₹2,50,000", merchant_name="Tanishq",
        merchant_category="Jewelry", city="Chennai",
        timestamp=datetime(2026, 4, 11, 2, 30, 0), hour=2,
        risk_score=90, risk_band="Critical"
    )


@pytest.fixture
def sample_rules():
    return [
        RuleResult(transaction_id="txn-001", rule_id="high_value", triggered=True,
                   details="Amount ₹2,50,000 exceeds threshold ₹1,00,000"),
        RuleResult(transaction_id="txn-001", rule_id="unusual_hours", triggered=True,
                   details="Transaction at 2:00 falls in suspicious window"),
        RuleResult(transaction_id="txn-001", rule_id="geo_anomaly", triggered=True,
                   details="City 'Chennai' not in usual cities: ['Mumbai', 'Pune']"),
    ]


@pytest.fixture
def sample_profile():
    return UserProfile(
        user_id="u1", name="Priya Patel",
        usual_cities=["Mumbai", "Pune"],
        usual_categories=["Groceries", "Electronics"]
    )


class TestBuildPrompt:
    def test_prompt_contains_transaction_context(self, analyzer, sample_txn, sample_rules, sample_profile):
        prompt = analyzer._build_prompt(sample_txn, sample_rules, sample_profile)
        assert "₹2,50,000" in prompt
        assert "Tanishq" in prompt
        assert "Jewelry" in prompt
        assert "Chennai" in prompt

    def test_prompt_contains_triggered_rules(self, analyzer, sample_txn, sample_rules, sample_profile):
        prompt = analyzer._build_prompt(sample_txn, sample_rules, sample_profile)
        assert "high_value" in prompt
        assert "unusual_hours" in prompt
        assert "geo_anomaly" in prompt

    def test_prompt_contains_risk_score(self, analyzer, sample_txn, sample_rules, sample_profile):
        prompt = analyzer._build_prompt(sample_txn, sample_rules, sample_profile)
        assert "90.0/100" in prompt
        assert "Critical" in prompt

    def test_prompt_contains_user_profile(self, analyzer, sample_txn, sample_rules, sample_profile):
        prompt = analyzer._build_prompt(sample_txn, sample_rules, sample_profile)
        assert "Priya Patel" in prompt
        assert "Mumbai" in prompt


class TestAnalyzeTransaction:
    @patch.object(GeminiAIAnalyzer, '_call_gemini_api')
    @patch.object(GeminiAIAnalyzer, '_get_client')
    def test_successful_analysis(self, mock_client, mock_api, analyzer, sample_txn, sample_rules, sample_profile):
        mock_api.return_value = "**Pattern Explanation**: High-value jewelry purchase in unusual city at 2 AM.\n**Risk Recommendation**: Investigate immediately."
        result = analyzer.analyze_transaction(sample_txn, sample_rules, sample_profile)
        assert result.status == AnalysisStatus.SUCCESS.value
        assert result.transaction_id == "txn-001"

    @patch.object(GeminiAIAnalyzer, '_call_gemini_api')
    @patch.object(GeminiAIAnalyzer, '_get_client')
    def test_failed_analysis_graceful_fallback(self, mock_client, mock_api, analyzer, sample_txn, sample_rules, sample_profile):
        mock_api.side_effect = Exception("API Error")
        result = analyzer.analyze_transaction(sample_txn, sample_rules, sample_profile)
        assert result.status == AnalysisStatus.FAILED.value
        assert "AI Analysis Unavailable" in result.pattern_explanation


class TestRetryLogic:
    @patch.object(GeminiAIAnalyzer, '_call_gemini_api')
    @patch.object(GeminiAIAnalyzer, '_get_client')
    @patch('core.ai_client.time.sleep')
    def test_retries_on_failure_then_succeeds(self, mock_sleep, mock_client, mock_api, analyzer):
        mock_api.side_effect = [Exception("fail"), Exception("fail"), "Success response"]
        result = analyzer._retry_with_backoff(lambda: analyzer._call_gemini_api("test"))
        assert result == "Success response"
        assert mock_sleep.call_count == 2

    @patch.object(GeminiAIAnalyzer, '_call_gemini_api')
    @patch.object(GeminiAIAnalyzer, '_get_client')
    @patch('core.ai_client.time.sleep')
    def test_raises_after_max_retries(self, mock_sleep, mock_client, mock_api, analyzer):
        mock_api.side_effect = Exception("persistent failure")
        with pytest.raises(Exception, match="persistent failure"):
            analyzer._retry_with_backoff(lambda: analyzer._call_gemini_api("test"))
        assert mock_sleep.call_count == 3

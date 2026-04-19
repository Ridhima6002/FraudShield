"""
Tests for Domain Models
"""
import pytest
from core.models import Transaction, UserProfile, RuleConfig, RuleResult, AIAnalysis, RiskBand

class TestTransaction:
    def test_format_inr(self):
        assert Transaction.format_inr(500) == "₹500"
        assert Transaction.format_inr(5000) == "₹5,000"
        assert Transaction.format_inr(150000) == "₹1,50,000"
        assert Transaction.format_inr(10000000) == "₹1,00,00,000"

    def test_format_inr_negative(self):
        assert Transaction.format_inr(-500) == "-₹500"
        assert Transaction.format_inr(-150000) == "-₹1,50,000"

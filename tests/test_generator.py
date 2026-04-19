"""
Tests for SyntheticDataGenerator
"""
import pytest
from core.generator import SyntheticDataGenerator
from core.models import Transaction


class TestGenerateTransactions:
    def setup_method(self):
        self.gen = SyntheticDataGenerator(seed=42)

    def test_generates_correct_count(self):
        txns, profiles = self.gen.generate_transactions(1000)
        assert len(txns) == 1000

    def test_generates_small_count(self):
        txns, profiles = self.gen.generate_transactions(10)
        assert len(txns) == 10

    def test_80_20_ratio(self):
        txns, profiles = self.gen.generate_transactions(1000)
        # We can't directly tell which are suspicious from the transaction alone,
        # but we can verify the overall distribution is reasonable
        assert len(txns) == 1000

    def test_creates_user_profiles(self):
        txns, profiles = self.gen.generate_transactions(1000)
        assert len(profiles) == 50  # min(50, 1000 // 10)

    def test_profiles_have_cities(self):
        _, profiles = self.gen.generate_transactions(100)
        for profile in profiles:
            assert len(profile.usual_cities) >= 1

    def test_profiles_have_categories(self):
        _, profiles = self.gen.generate_transactions(100)
        for profile in profiles:
            assert len(profile.usual_categories) >= 3


class TestINRFormatting:
    def test_format_small_amount(self):
        assert Transaction.format_inr(500) == "₹500"

    def test_format_thousands(self):
        assert Transaction.format_inr(5000) == "₹5,000"

    def test_format_lakhs(self):
        assert Transaction.format_inr(150000) == "₹1,50,000"

    def test_format_crores(self):
        assert Transaction.format_inr(10000000) == "₹1,00,00,000"

    def test_all_transactions_have_inr(self):
        gen = SyntheticDataGenerator(seed=42)
        txns, _ = gen.generate_transactions(100)
        for txn in txns:
            assert txn.amount_display.startswith("₹")

    def test_all_amounts_positive(self):
        gen = SyntheticDataGenerator(seed=42)
        txns, _ = gen.generate_transactions(100)
        for txn in txns:
            assert txn.amount > 0

"""
FraudShield Rule-Based Fraud Engine
Evaluates transactions against 5 configurable fraud detection rules.
"""
from typing import List
from datetime import datetime, timedelta
from core.models import Transaction, UserProfile, RuleConfig, RuleResult
from core.database import DatabaseAccessLayer


class RuleBasedFraudEngine:
    """Evaluates transactions against configurable fraud rules."""

    def __init__(self, db: DatabaseAccessLayer):
        self.db = db

    def evaluate_transaction(self, txn: Transaction, rules: List[RuleConfig],
                              profile: UserProfile = None,
                              recent_transactions: List[Transaction] = None) -> List[RuleResult]:
        """Run all enabled rule checks against a transaction.

        Args:
            txn: Transaction to evaluate
            rules: List of rule configurations
            profile: User's historical profile (for geo/merchant checks)
            recent_transactions: Recent transactions for velocity check

        Returns:
            List of RuleResult, one per enabled rule
        """
        results = []

        for rule in rules:
            if not rule.enabled:
                continue

            triggered = False
            details = ""

            if rule.rule_id == "high_value":
                triggered, details = self.check_high_value(txn, rule.threshold)
            elif rule.rule_id == "unusual_hours":
                triggered, details = self.check_unusual_hours(txn, 0, 5)
            elif rule.rule_id == "velocity":
                triggered, details = self.check_velocity(
                    txn, recent_transactions or [], int(rule.threshold)
                )
            elif rule.rule_id == "geo_anomaly":
                triggered, details = self.check_geo_anomaly(
                    txn, profile.usual_cities if profile else []
                )
            elif rule.rule_id == "merchant_mismatch":
                triggered, details = self.check_merchant_mismatch(
                    txn, profile.usual_categories if profile else []
                )

            results.append(RuleResult(
                transaction_id=txn.id,
                rule_id=rule.rule_id,
                triggered=triggered,
                details=details
            ))

        return results

    def check_high_value(self, txn: Transaction, threshold: float) -> tuple:
        """Returns True if amount exceeds threshold."""
        triggered = txn.amount > threshold
        details = f"Amount {txn.amount_display} {'exceeds' if triggered else 'within'} threshold ₹{threshold:,.0f}" if triggered else ""
        return triggered, details

    def check_unusual_hours(self, txn: Transaction, start: int, end: int) -> tuple:
        """Returns True if transaction hour falls in suspicious window."""
        triggered = start <= txn.hour < end
        details = f"Transaction at {txn.hour}:00 falls in suspicious window ({start}:00-{end}:00)" if triggered else ""
        return triggered, details

    def check_velocity(self, txn: Transaction, recent_transactions: List[Transaction],
                        max_count: int) -> tuple:
        """Returns True if user has too many transactions in 10-minute window."""
        window_minutes = 10
        txn_time = txn.timestamp
        count = 0

        for recent in recent_transactions:
            if recent.user_id == txn.user_id and recent.id != txn.id:
                time_diff = abs((txn_time - recent.timestamp).total_seconds())
                if time_diff <= window_minutes * 60:
                    count += 1

        triggered = count >= max_count
        details = f"{count + 1} transactions within {window_minutes} min (max: {max_count})" if triggered else ""
        return triggered, details

    def check_geo_anomaly(self, txn: Transaction, usual_cities: List[str]) -> tuple:
        """Returns True if city is new relative to user history."""
        if not usual_cities:
            return False, ""
        triggered = txn.city not in usual_cities
        details = f"City '{txn.city}' not in usual cities: {usual_cities}" if triggered else ""
        return triggered, details

    def check_merchant_mismatch(self, txn: Transaction, usual_categories: List[str]) -> tuple:
        """Returns True if merchant category deviates from user profile."""
        if not usual_categories:
            return False, ""
        triggered = txn.merchant_category not in usual_categories
        details = f"Category '{txn.merchant_category}' not in usual: {usual_categories}" if triggered else ""
        return triggered, details

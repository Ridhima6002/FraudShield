"""
FraudShield Weighted Risk Scorer
Computes composite risk scores using weighted average formula.
"""
from typing import List, Dict
from core.models import RuleResult, RuleConfig, RiskBand


class WeightedRiskScorer:
    """Calculates weighted average risk scores from rule signals."""

    def calculate_score(self, rule_results: List[RuleResult],
                         rule_configs: List[RuleConfig]) -> float:
        """Compute risk_score = Σ(rule_score_i × weight_i) producing 0-100.

        Where rule_score_i = 100 if rule triggered, 0 if not.

        Args:
            rule_results: Evaluation results from RuleBasedFraudEngine
            rule_configs: Rule configurations with weights

        Returns:
            Raw weighted score (may exceed 0-100 due to floating point)
        """
        # Build weight lookup from enabled configs
        weight_map = {
            rc.rule_id: rc.weight
            for rc in rule_configs
            if rc.enabled
        }

        score = 0.0
        for result in rule_results:
            weight = weight_map.get(result.rule_id, 0.0)
            rule_score = 100.0 if result.triggered else 0.0
            score += rule_score * weight

        return score

    def normalize_score(self, raw_score: float) -> int:
        """Clamp and round score to 0-100 integer range."""
        return max(0, min(100, round(raw_score)))

    def assign_risk_band(self, score: int) -> str:
        """Assign risk band based on score thresholds.

        Low:      0-30
        Medium:  31-60
        High:    61-80
        Critical: 81-100
        """
        if score <= 30:
            return RiskBand.LOW.value
        elif score <= 60:
            return RiskBand.MEDIUM.value
        elif score <= 80:
            return RiskBand.HIGH.value
        else:
            return RiskBand.CRITICAL.value

    def score_transaction(self, rule_results: List[RuleResult],
                           rule_configs: List[RuleConfig]) -> tuple:
        """Full scoring pipeline: calculate → normalize → assign band.

        Returns:
            Tuple of (score: int, risk_band: str)
        """
        raw = self.calculate_score(rule_results, rule_configs)
        score = self.normalize_score(raw)
        band = self.assign_risk_band(score)
        return score, band

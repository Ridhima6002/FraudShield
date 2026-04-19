"""
FraudShield Gemini AI Analyzer
Sends high-risk transactions to Gemini 3.1 Pro for pattern analysis.
"""
import os
import time
import logging
from typing import Optional
from datetime import datetime
from core.models import Transaction, RuleResult, AIAnalysis, AnalysisStatus, UserProfile

logger = logging.getLogger(__name__)


class GeminiAIAnalyzer:
    """Analyzes flagged transactions using Gemini 3.1 Pro."""

    def __init__(self, api_key: str = None, max_retries: int = 3):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.max_retries = max_retries
        self._client = None

    def _get_client(self):
        """Lazy-initialize the Gemini client."""
        if self._client is None:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self._client = genai.GenerativeModel("gemini-2.0-flash")
            except Exception as e:
                logger.error(f"Failed to initialize Gemini client: {e}")
                raise
        return self._client

    def analyze_transaction(self, txn: Transaction,
                             rule_results: list,
                             profile: UserProfile = None) -> AIAnalysis:
        """Full pipeline: build prompt → call API with retry → parse response.

        Args:
            txn: The high-risk transaction to analyze
            rule_results: Which rules were triggered
            profile: User profile for context

        Returns:
            AIAnalysis with explanation and recommendation
        """
        prompt = self._build_prompt(txn, rule_results, profile)

        analysis = AIAnalysis(
            transaction_id=txn.id,
            prompt_sent=prompt,
            analyzed_at=datetime.now()
        )

        try:
            response = self._retry_with_backoff(
                lambda: self._call_gemini_api(prompt)
            )
            analysis.ai_response = response
            analysis.pattern_explanation = self._extract_section(response, "Pattern Explanation")
            analysis.recommendation = self._extract_section(response, "Risk Recommendation")
            analysis.status = AnalysisStatus.SUCCESS.value
        except Exception as e:
            logger.warning(f"Gemini analysis failed for txn {txn.id}: {e}")
            analysis.ai_response = f"Error: {str(e)}"
            analysis.pattern_explanation = "AI Analysis Unavailable"
            analysis.recommendation = "Review manually based on rule-based score"
            analysis.status = AnalysisStatus.FAILED.value

        return analysis

    def _build_prompt(self, txn: Transaction, rule_results: list,
                       profile: UserProfile = None) -> str:
        """Construct structured Gemini prompt with transaction context + triggered rules."""
        triggered_rules = [r for r in rule_results if r.triggered]
        rules_text = "\n".join(
            f"- [{r.rule_id}]: {r.details}" for r in triggered_rules
        ) if triggered_rules else "- No specific rules triggered"

        profile_cities = ", ".join(profile.usual_cities) if profile and profile.usual_cities else "Unknown"
        profile_categories = ", ".join(profile.usual_categories) if profile and profile.usual_categories else "Unknown"
        profile_name = profile.name if profile else "Unknown"

        return f"""You are a fraud detection analyst at an Indian bank.

## Transaction Context
- Transaction ID: {txn.id}
- Amount: {txn.amount_display}
- Merchant: {txn.merchant_name} ({txn.merchant_category})
- City: {txn.city}
- Time: {txn.timestamp}
- Account Holder: {profile_name}
- Usual Cities: {profile_cities}
- Usual Categories: {profile_categories}

## Triggered Rules
{rules_text}

## Risk Score
- Weighted Score: {txn.risk_score}/100
- Risk Band: {txn.risk_band}

## Instructions
Based on the transaction context and triggered rules above, provide:
1. **Pattern Explanation**: Why does this transaction appear suspicious? Reference the specific triggered rules and transaction attributes.
2. **Risk Recommendation**: Should this transaction be investigated, blocked, or monitored? Provide reasoning.
Keep the response concise (under 200 words)."""

    def _call_gemini_api(self, prompt: str) -> str:
        """Raw Gemini API invocation."""
        client = self._get_client()
        response = client.generate_content(prompt)
        return response.text

    def _retry_with_backoff(self, func, max_retries: int = None) -> str:
        """Generic 3-retry wrapper with exponential backoff.

        Args:
            func: Callable to execute
            max_retries: Override default max retries

        Returns:
            Response string on success

        Raises:
            Last exception if all retries exhausted
        """
        retries = max_retries or self.max_retries
        last_error = None

        for attempt in range(retries):
            try:
                return func()
            except Exception as e:
                last_error = e
                wait_time = 2 ** attempt  # 1s, 2s, 4s
                logger.warning(
                    f"Gemini API attempt {attempt + 1}/{retries} failed: {e}. "
                    f"Retrying in {wait_time}s..."
                )
                time.sleep(wait_time)

        raise last_error

    def _extract_section(self, response: str, section_name: str) -> str:
        """Extract a section from structured Gemini response."""
        lines = response.split("\n")
        capture = False
        result = []

        for line in lines:
            if section_name.lower() in line.lower():
                capture = True
                # Include the line if it has content after the header
                content = line.split(":", 1)[-1].strip() if ":" in line else ""
                if content:
                    result.append(content)
                continue
            if capture:
                if line.strip().startswith("**") and section_name.lower() not in line.lower():
                    break
                if line.strip().startswith("#"):
                    break
                if line.strip():
                    result.append(line.strip())

        return " ".join(result) if result else response[:500]

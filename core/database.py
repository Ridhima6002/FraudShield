"""
FraudShield Database Access Layer
SQLite storage for transactions, rules, profiles, and analysis results.
"""
import sqlite3
import json
from typing import List, Optional, Dict
from datetime import datetime
from core.models import (
    Transaction, UserProfile, RuleConfig, RuleResult,
    AIAnalysis, AnalyticsSummary, RiskBand
)


# Default fraud detection rules seeded on first init
DEFAULT_RULES = [
    RuleConfig(
        rule_id="high_value",
        rule_name="High Value Transaction",
        description="Transaction amount exceeds threshold",
        threshold=100000.0,  # ₹1,00,000
        weight=0.30,
        enabled=True
    ),
    RuleConfig(
        rule_id="unusual_hours",
        rule_name="Unusual Transaction Hours",
        description="Transaction between midnight and 5 AM",
        threshold=0.0,  # Not used, hours checked directly
        weight=0.15,
        enabled=True
    ),
    RuleConfig(
        rule_id="velocity",
        rule_name="Rapid Successive Transactions",
        description="Multiple transactions within short time window",
        threshold=3.0,  # Max 3 transactions in 10 minutes
        weight=0.25,
        enabled=True
    ),
    RuleConfig(
        rule_id="geo_anomaly",
        rule_name="Geographic Anomaly",
        description="Transaction from city not in user history",
        threshold=0.0,  # Not used, city check is boolean
        weight=0.20,
        enabled=True
    ),
    RuleConfig(
        rule_id="merchant_mismatch",
        rule_name="Merchant Category Mismatch",
        description="Merchant category outside user's usual pattern",
        threshold=0.0,  # Not used, category check is boolean
        weight=0.10,
        enabled=True
    ),
]


class DatabaseAccessLayer:
    """Abstracts all SQLite operations for FraudShield."""

    def __init__(self, db_path: str = "fraudshield.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()
        self._seed_default_rules()

    def _init_schema(self):
        """Create all tables if they don't exist."""
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                amount REAL NOT NULL,
                amount_display TEXT DEFAULT '',
                merchant_name TEXT NOT NULL,
                merchant_category TEXT NOT NULL,
                city TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                hour INTEGER NOT NULL,
                risk_score REAL DEFAULT 0.0,
                risk_band TEXT DEFAULT 'Low',
                status TEXT DEFAULT 'Pending'
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_profiles (
                user_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                usual_cities TEXT DEFAULT '[]',
                usual_categories TEXT DEFAULT '[]',
                transaction_count INTEGER DEFAULT 0
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rule_configs (
                rule_id TEXT PRIMARY KEY,
                rule_name TEXT NOT NULL,
                description TEXT DEFAULT '',
                threshold REAL DEFAULT 0.0,
                weight REAL DEFAULT 0.2,
                enabled INTEGER DEFAULT 1
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rule_results (
                id TEXT PRIMARY KEY,
                transaction_id TEXT NOT NULL,
                rule_id TEXT NOT NULL,
                triggered INTEGER DEFAULT 0,
                details TEXT DEFAULT '',
                FOREIGN KEY (transaction_id) REFERENCES transactions(id),
                FOREIGN KEY (rule_id) REFERENCES rule_configs(rule_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ai_analyses (
                id TEXT PRIMARY KEY,
                transaction_id TEXT NOT NULL,
                prompt_sent TEXT DEFAULT '',
                ai_response TEXT DEFAULT '',
                pattern_explanation TEXT DEFAULT '',
                recommendation TEXT DEFAULT '',
                retry_count INTEGER DEFAULT 0,
                status TEXT DEFAULT 'Pending',
                analyzed_at TEXT,
                FOREIGN KEY (transaction_id) REFERENCES transactions(id)
            )
        """)

        self.conn.commit()

    def _seed_default_rules(self):
        """Insert default rule configs if none exist."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM rule_configs")
        count = cursor.fetchone()[0]
        if count == 0:
            for rule in DEFAULT_RULES:
                cursor.execute(
                    "INSERT INTO rule_configs (rule_id, rule_name, description, threshold, weight, enabled) VALUES (?, ?, ?, ?, ?, ?)",
                    (rule.rule_id, rule.rule_name, rule.description,
                     rule.threshold, rule.weight, int(rule.enabled))
                )
            self.conn.commit()

    # --- Transaction Operations ---

    def save_transactions(self, transactions: List[Transaction]) -> None:
        """Bulk-insert transactions into SQLite."""
        cursor = self.conn.cursor()
        for txn in transactions:
            cursor.execute(
                """INSERT OR REPLACE INTO transactions 
                   (id, user_id, amount, amount_display, merchant_name, merchant_category,
                    city, timestamp, hour, risk_score, risk_band, status) 
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (txn.id, txn.user_id, txn.amount, txn.amount_display,
                 txn.merchant_name, txn.merchant_category, txn.city,
                 txn.timestamp.isoformat(), txn.hour, txn.risk_score,
                 txn.risk_band, txn.status)
            )
        self.conn.commit()

    def get_transactions(self, filters: Optional[Dict] = None) -> List[Transaction]:
        """Query transactions with optional filters."""
        cursor = self.conn.cursor()
        query = "SELECT * FROM transactions"
        params = []

        if filters:
            conditions = []
            if "risk_band" in filters:
                conditions.append("risk_band = ?")
                params.append(filters["risk_band"])
            if "status" in filters:
                conditions.append("status = ?")
                params.append(filters["status"])
            if "user_id" in filters:
                conditions.append("user_id = ?")
                params.append(filters["user_id"])
            if "min_score" in filters:
                conditions.append("risk_score >= ?")
                params.append(filters["min_score"])
            if conditions:
                query += " WHERE " + " AND ".join(conditions)

        query += " ORDER BY risk_score DESC"
        cursor.execute(query, params)
        rows = cursor.fetchall()

        return [
            Transaction(
                id=row["id"], user_id=row["user_id"], amount=row["amount"],
                amount_display=row["amount_display"],
                merchant_name=row["merchant_name"],
                merchant_category=row["merchant_category"],
                city=row["city"], timestamp=datetime.fromisoformat(row["timestamp"]),
                hour=row["hour"], risk_score=row["risk_score"],
                risk_band=row["risk_band"], status=row["status"]
            )
            for row in rows
        ]

    def update_transaction_scores(self, transaction_id: str, risk_score: float,
                                   risk_band: str, status: str) -> None:
        """Update a transaction's risk score and band."""
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE transactions SET risk_score = ?, risk_band = ?, status = ? WHERE id = ?",
            (risk_score, risk_band, status, transaction_id)
        )
        self.conn.commit()

    # --- User Profile Operations ---

    def save_user_profiles(self, profiles: List[UserProfile]) -> None:
        """Bulk-insert user profiles."""
        cursor = self.conn.cursor()
        for profile in profiles:
            cursor.execute(
                "INSERT OR REPLACE INTO user_profiles (user_id, name, usual_cities, usual_categories, transaction_count) VALUES (?, ?, ?, ?, ?)",
                (profile.user_id, profile.name,
                 json.dumps(profile.usual_cities),
                 json.dumps(profile.usual_categories),
                 profile.transaction_count)
            )
        self.conn.commit()

    def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """Get a user profile by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM user_profiles WHERE user_id = ?", (user_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        return UserProfile(
            user_id=row["user_id"], name=row["name"],
            usual_cities=json.loads(row["usual_cities"]),
            usual_categories=json.loads(row["usual_categories"]),
            transaction_count=row["transaction_count"]
        )

    # --- Rule Config Operations ---

    def get_rule_configs(self) -> List[RuleConfig]:
        """Read all rule threshold configurations."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM rule_configs")
        rows = cursor.fetchall()
        return [
            RuleConfig(
                rule_id=row["rule_id"], rule_name=row["rule_name"],
                description=row["description"], threshold=row["threshold"],
                weight=row["weight"], enabled=bool(row["enabled"])
            )
            for row in rows
        ]

    def update_rule_config(self, rule_id: str, config: RuleConfig) -> None:
        """Update a specific rule threshold."""
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE rule_configs SET rule_name = ?, description = ?, threshold = ?, weight = ?, enabled = ? WHERE rule_id = ?",
            (config.rule_name, config.description, config.threshold,
             config.weight, int(config.enabled), rule_id)
        )
        self.conn.commit()

    # --- Rule Result Operations ---

    def save_rule_results(self, results: List[RuleResult]) -> None:
        """Bulk-insert rule evaluation results."""
        cursor = self.conn.cursor()
        for result in results:
            cursor.execute(
                "INSERT OR REPLACE INTO rule_results (id, transaction_id, rule_id, triggered, details) VALUES (?, ?, ?, ?, ?)",
                (result.id, result.transaction_id, result.rule_id,
                 int(result.triggered), result.details)
            )
        self.conn.commit()

    def get_rule_results(self, transaction_id: str) -> List[RuleResult]:
        """Get rule results for a transaction."""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM rule_results WHERE transaction_id = ?",
            (transaction_id,)
        )
        rows = cursor.fetchall()
        return [
            RuleResult(
                id=row["id"], transaction_id=row["transaction_id"],
                rule_id=row["rule_id"], triggered=bool(row["triggered"]),
                details=row["details"]
            )
            for row in rows
        ]

    # --- AI Analysis Operations ---

    def save_analysis_result(self, analysis: AIAnalysis) -> None:
        """Persist Gemini AI analysis output."""
        cursor = self.conn.cursor()
        analyzed_at = analysis.analyzed_at.isoformat() if analysis.analyzed_at else None
        cursor.execute(
            """INSERT OR REPLACE INTO ai_analyses 
               (id, transaction_id, prompt_sent, ai_response, pattern_explanation,
                recommendation, retry_count, status, analyzed_at) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (analysis.id, analysis.transaction_id, analysis.prompt_sent,
             analysis.ai_response, analysis.pattern_explanation,
             analysis.recommendation, analysis.retry_count,
             analysis.status, analyzed_at)
        )
        self.conn.commit()

    def get_analysis(self, transaction_id: str) -> Optional[AIAnalysis]:
        """Get AI analysis for a transaction."""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM ai_analyses WHERE transaction_id = ?",
            (transaction_id,)
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return AIAnalysis(
            id=row["id"], transaction_id=row["transaction_id"],
            prompt_sent=row["prompt_sent"], ai_response=row["ai_response"],
            pattern_explanation=row["pattern_explanation"],
            recommendation=row["recommendation"],
            retry_count=row["retry_count"], status=row["status"],
            analyzed_at=datetime.fromisoformat(row["analyzed_at"]) if row["analyzed_at"] else None
        )

    # --- Analytics Operations ---

    def get_analytics_summary(self) -> dict:
        """Aggregate fraud metrics for dashboard charts."""
        cursor = self.conn.cursor()

        # Total and band counts
        cursor.execute("SELECT COUNT(*) FROM transactions")
        total = cursor.fetchone()[0]

        cursor.execute("SELECT risk_band, COUNT(*) as cnt FROM transactions GROUP BY risk_band")
        band_counts = {row["risk_band"]: row["cnt"] for row in cursor.fetchall()}

        cursor.execute("SELECT AVG(risk_score) FROM transactions")
        avg_score = cursor.fetchone()[0] or 0.0

        # Flagged = Medium + High + Critical
        flagged = band_counts.get("Medium", 0) + band_counts.get("High", 0) + band_counts.get("Critical", 0)

        return {
            "total_transactions": total,
            "flagged_count": flagged,
            "average_score": round(avg_score, 2),
            "critical_count": band_counts.get("Critical", 0),
            "high_count": band_counts.get("High", 0),
            "medium_count": band_counts.get("Medium", 0),
            "low_count": band_counts.get("Low", 0),
        }

    def close(self):
        """Close database connection."""
        self.conn.close()

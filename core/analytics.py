"""
FraudShield Analytics Engine
Aggregates fraud metrics for dashboard visualization.
"""
from typing import List, Dict
from core.database import DatabaseAccessLayer
from core.models import AnalyticsSummary


class AnalyticsEngine:
    """Computes aggregated fraud analytics for dashboard charts."""

    def __init__(self, db: DatabaseAccessLayer):
        self.db = db

    def get_fraud_rate_trend(self) -> List[dict]:
        """Fraud rate over time (daily grouping).

        Returns:
            List of {date, total_count, flagged_count, fraud_rate}
        """
        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT 
                DATE(timestamp) as date,
                COUNT(*) as total_count,
                SUM(CASE WHEN risk_score > 30 THEN 1 ELSE 0 END) as flagged_count
            FROM transactions
            GROUP BY DATE(timestamp)
            ORDER BY date
        """)
        rows = cursor.fetchall()
        return [
            {
                "date": row["date"],
                "total_count": row["total_count"],
                "flagged_count": row["flagged_count"],
                "fraud_rate": round(row["flagged_count"] / row["total_count"] * 100, 2)
                    if row["total_count"] > 0 else 0
            }
            for row in rows
        ]

    def get_category_breakdown(self) -> List[dict]:
        """Fraud counts by merchant category.

        Returns:
            List of {category, total_count, flagged_count, fraud_rate}
        """
        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT 
                merchant_category as category,
                COUNT(*) as total_count,
                SUM(CASE WHEN risk_score > 30 THEN 1 ELSE 0 END) as flagged_count
            FROM transactions
            GROUP BY merchant_category
            ORDER BY flagged_count DESC
        """)
        rows = cursor.fetchall()
        return [
            {
                "category": row["category"],
                "total_count": row["total_count"],
                "flagged_count": row["flagged_count"],
                "fraud_rate": round(row["flagged_count"] / row["total_count"] * 100, 2)
                    if row["total_count"] > 0 else 0
            }
            for row in rows
        ]

    def get_risk_distribution(self) -> List[dict]:
        """Histogram of risk scores across bands.

        Returns:
            List of {band, count, percentage}
        """
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT COUNT(*) as total FROM transactions")
        total = cursor.fetchone()["total"]

        cursor.execute("""
            SELECT risk_band as band, COUNT(*) as count
            FROM transactions
            GROUP BY risk_band
        """)
        rows = cursor.fetchall()
        return [
            {
                "band": row["band"],
                "count": row["count"],
                "percentage": round(row["count"] / total * 100, 2) if total > 0 else 0
            }
            for row in rows
        ]

    def get_top_flagged_merchants(self, top_n: int = 10) -> List[dict]:
        """Top N merchants by flagged transaction count.

        Returns:
            List of {merchant_name, category, flagged_count, avg_score}
        """
        cursor = self.db.conn.cursor()
        cursor.execute(f"""
            SELECT 
                merchant_name,
                merchant_category as category,
                COUNT(*) as flagged_count,
                ROUND(AVG(risk_score), 2) as avg_score
            FROM transactions
            WHERE risk_score > 30
            GROUP BY merchant_name, merchant_category
            ORDER BY flagged_count DESC
            LIMIT ?
        """, (top_n,))
        rows = cursor.fetchall()
        return [
            {
                "merchant_name": row["merchant_name"],
                "category": row["category"],
                "flagged_count": row["flagged_count"],
                "avg_score": row["avg_score"]
            }
            for row in rows
        ]

    def get_summary_stats(self) -> dict:
        """Overall summary statistics.

        Returns:
            {total_transactions, flagged_count, average_score, critical_count}
        """
        return self.db.get_analytics_summary()

    def get_full_analytics(self) -> AnalyticsSummary:
        """Get complete analytics summary for dashboard."""
        stats = self.get_summary_stats()
        return AnalyticsSummary(
            total_transactions=stats["total_transactions"],
            flagged_count=stats["flagged_count"],
            average_score=stats["average_score"],
            critical_count=stats["critical_count"],
            high_count=stats["high_count"],
            medium_count=stats["medium_count"],
            low_count=stats["low_count"],
            fraud_rate_trend=self.get_fraud_rate_trend(),
            category_breakdown=self.get_category_breakdown(),
            risk_distribution=self.get_risk_distribution(),
            top_flagged_merchants=self.get_top_flagged_merchants()
        )

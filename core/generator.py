"""
FraudShield Synthetic Data Generator
Generates 1,000 INR-localized transactions with fraud patterns.
"""
import random
import uuid
from datetime import datetime, timedelta
from typing import List, Tuple
from core.models import Transaction, UserProfile


# Indian context data
INDIAN_CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata",
    "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Surat", "Chandigarh", "Kochi", "Indore", "Nagpur"
]

INDIAN_NAMES = [
    "Aarav Sharma", "Priya Patel", "Rohan Gupta", "Sneha Reddy", "Vikram Singh",
    "Ananya Nair", "Arjun Mehta", "Diya Iyer", "Karthik Rao", "Meera Joshi",
    "Rahul Verma", "Pooja Desai", "Aditya Kumar", "Neha Bhatt", "Sanjay Mishra",
    "Kavya Menon", "Amit Tiwari", "Riya Agarwal", "Deepak Pandey", "Swati Kulkarni",
    "Manish Saxena", "Anjali Dubey", "Nikhil Bose", "Tanvi Choudhary", "Vivek Malhotra",
    "Ishita Banerjee", "Rajesh Pillai", "Shreya Das", "Gaurav Thakur", "Nidhi Srivastava",
    "Akash Hegde", "Pallavi Kapoor", "Suresh Naik", "Divya Chauhan", "Harsh Jain",
    "Ruchi Goswami", "Ashwin Nambiar", "Sunita Prasad", "Vijay Rathore", "Komal Gill",
    "Tushar Shetty", "Rekha Bhat", "Pranav Deshpande", "Nisha Sethi", "Arun Khatri",
    "Bhavna Garg", "Sachin Patil", "Madhavi Reddy", "Ravi Shankar", "Geeta Mukherjee"
]

MERCHANT_CATEGORIES = [
    "Groceries", "Electronics", "Clothing", "Dining", "Fuel",
    "Healthcare", "Entertainment", "Travel", "Utilities", "Jewelry"
]

MERCHANT_NAMES = {
    "Groceries": ["BigBasket", "DMart", "Reliance Fresh", "More Megastore", "Star Bazaar"],
    "Electronics": ["Croma", "Vijay Sales", "Reliance Digital", "Amazon India", "Flipkart"],
    "Clothing": ["Myntra", "Zara India", "Westside", "Pantaloons", "FabIndia"],
    "Dining": ["Swiggy", "Zomato", "Dominos India", "Haldirams", "Barbeque Nation"],
    "Fuel": ["Indian Oil", "Bharat Petroleum", "HP Petrol", "Shell India", "Reliance Petrol"],
    "Healthcare": ["Apollo Pharmacy", "MedPlus", "Netmeds", "1mg", "PharmEasy"],
    "Entertainment": ["BookMyShow", "PVR Cinemas", "Netflix India", "Hotstar", "Spotify India"],
    "Travel": ["MakeMyTrip", "IRCTC", "Yatra", "Ola", "Uber India"],
    "Utilities": ["Jio", "Airtel", "BSNL", "Tata Power", "Mahanagar Gas"],
    "Jewelry": ["Tanishq", "Kalyan Jewellers", "Malabar Gold", "PC Jeweller", "Senco Gold"],
}


class SyntheticDataGenerator:
    """Generates synthetic INR-localized banking transactions."""

    def __init__(self, seed: int = None):
        if seed is not None:
            random.seed(seed)

    def generate_transactions(self, count: int = 1000) -> Tuple[List[Transaction], List[UserProfile]]:
        """Generate `count` transactions with 80% normal / 20% suspicious.

        Returns:
            Tuple of (transactions, user_profiles)
        """
        # Create user profiles
        num_profiles = min(50, count // 10)
        profiles = self._create_user_profiles(num_profiles)

        # Calculate split
        suspicious_count = int(count * 0.20)
        normal_count = count - suspicious_count

        transactions = []
        base_time = datetime(2026, 4, 1, 8, 0, 0)

        # Generate normal transactions
        for i in range(normal_count):
            profile = random.choice(profiles)
            txn = self._create_normal_transaction(profile, base_time + timedelta(minutes=random.randint(0, 14400)))
            transactions.append(txn)

        # Generate suspicious transactions
        fraud_patterns = ["high_value", "unusual_hours", "velocity", "geo_anomaly", "merchant_mismatch"]
        pattern_weights = [0.25, 0.25, 0.20, 0.15, 0.15]  # Distribution of fraud patterns

        for i in range(suspicious_count):
            profile = random.choice(profiles)
            pattern = random.choices(fraud_patterns, weights=pattern_weights, k=1)[0]
            txn = self._create_suspicious_transaction(
                profile, pattern,
                base_time + timedelta(minutes=random.randint(0, 14400))
            )
            transactions.append(txn)

        # Shuffle to mix normal and suspicious
        random.shuffle(transactions)

        # Update profile transaction counts
        for profile in profiles:
            profile.transaction_count = sum(
                1 for t in transactions if t.user_id == profile.user_id
            )

        return transactions, profiles

    def _create_user_profiles(self, count: int) -> List[UserProfile]:
        """Create synthetic user profiles with Indian context."""
        profiles = []
        names = random.sample(INDIAN_NAMES, min(count, len(INDIAN_NAMES)))

        for name in names:
            usual_cities = random.sample(INDIAN_CITIES, k=random.randint(1, 3))
            usual_categories = random.sample(MERCHANT_CATEGORIES, k=random.randint(3, 6))
            profiles.append(UserProfile(
                name=name,
                usual_cities=usual_cities,
                usual_categories=usual_categories
            ))

        return profiles

    def _create_normal_transaction(self, profile: UserProfile, timestamp: datetime) -> Transaction:
        """Generate a single benign transaction."""
        category = random.choice(profile.usual_categories) if profile.usual_categories else random.choice(MERCHANT_CATEGORIES)
        city = random.choice(profile.usual_cities) if profile.usual_cities else random.choice(INDIAN_CITIES)
        merchant = random.choice(MERCHANT_NAMES.get(category, ["Generic Store"]))

        # Normal amounts: ₹100 – ₹50,000
        amount = round(random.uniform(100, 50000), 2)
        # Normal hours: 8 AM – 10 PM
        hour = random.randint(8, 22)
        adjusted_timestamp = timestamp.replace(hour=hour, minute=random.randint(0, 59))

        return Transaction(
            user_id=profile.user_id,
            amount=amount,
            amount_display=Transaction.format_inr(amount),
            merchant_name=merchant,
            merchant_category=category,
            city=city,
            timestamp=adjusted_timestamp,
            hour=hour
        )

    def _create_suspicious_transaction(self, profile: UserProfile, pattern: str,
                                        timestamp: datetime) -> Transaction:
        """Generate a transaction matching a specific fraud pattern."""
        category = random.choice(profile.usual_categories) if profile.usual_categories else random.choice(MERCHANT_CATEGORIES)
        city = random.choice(profile.usual_cities) if profile.usual_cities else random.choice(INDIAN_CITIES)
        merchant = random.choice(MERCHANT_NAMES.get(category, ["Generic Store"]))
        amount = round(random.uniform(100, 50000), 2)
        hour = random.randint(8, 22)

        if pattern == "high_value":
            amount = round(random.uniform(100000, 1000000), 2)  # ₹1,00,000 – ₹10,00,000

        elif pattern == "unusual_hours":
            hour = random.randint(0, 4)  # Midnight to 5 AM

        elif pattern == "velocity":
            pass  # Velocity is checked across transactions, not single txn attribute

        elif pattern == "geo_anomaly":
            # Pick a city NOT in user's usual cities
            other_cities = [c for c in INDIAN_CITIES if c not in profile.usual_cities]
            if other_cities:
                city = random.choice(other_cities)

        elif pattern == "merchant_mismatch":
            # Pick a category NOT in user's usual categories
            other_categories = [c for c in MERCHANT_CATEGORIES if c not in profile.usual_categories]
            if other_categories:
                category = random.choice(other_categories)
                merchant = random.choice(MERCHANT_NAMES.get(category, ["Generic Store"]))

        adjusted_timestamp = timestamp.replace(hour=hour, minute=random.randint(0, 59))

        return Transaction(
            user_id=profile.user_id,
            amount=amount,
            amount_display=Transaction.format_inr(amount),
            merchant_name=merchant,
            merchant_category=category,
            city=city,
            timestamp=adjusted_timestamp,
            hour=hour
        )

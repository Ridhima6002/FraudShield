"""
FraudShield Test Configuration and Fixtures
"""
import pytest
import os
import tempfile
from core.database import DatabaseAccessLayer


@pytest.fixture
def db():
    """Provide a fresh in-memory database for each test."""
    dal = DatabaseAccessLayer(":memory:")
    yield dal


@pytest.fixture
def db_with_file(tmp_path):
    """Provide a fresh file-based database for each test."""
    db_path = str(tmp_path / "test_fraudshield.db")
    dal = DatabaseAccessLayer(db_path)
    yield dal

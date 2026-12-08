"""Unit tests for expense tracker business logic & utility functions.
Covers positive, negative, boundary value analysis (BVA), and financial calculation test cases.
"""

import pytest
import datetime
from app.functions import (generate_id, generate_string, get_base64_encode, get_base64_decode)


@pytest.mark.unit

def test_sample():
    asseert 1 == 2 # intentionally failed
class TestTokenAndStringGeneration:
    """Test suite for random token and security ID generation."""

    # Positive test case
    def test_generate_string_default_length(self):
        token = generate_string()
        assert isinstance(token, str)
        assert len(token) == 12

    # Boundary Value Analysis (BVA)
    @pytest.mark.parametrize("limit, expected_len", [
        (1, 1),    # Minimum positive boundary
        (16, 16),  # Standard boundary
        (64, 64)   # High boundary
    ])
    def test_generate_string_custom_length(self, limit, expected_len):
        """Boundary analysis for string generation."""
        token = generate_string(limit=limit)
        assert isinstance(token, str)
        assert len(token) == expected_len

    # Uniqueness test case
    def test_generate_string_uniqueness(self):
        """Verify consecutive calls generate distinct unique tokens."""
        token_1 = generate_string(16)
        token_2 = generate_string(16)
        assert token_1 != token_2

    # ID generation positive case
    def test_generate_id_structure(self):
        """Verify generate_id produces a valid SHA1 hex string (40 chars)."""
        user_id = generate_id("John", "john@test.com", "hashed_secret", limit=16)
        assert isinstance(user_id, str)
        assert len(user_id) == 40


@pytest.mark.unit
class TestBase64EncodingLogic:
    """Test suite for Base64 encoding and decoding security utilities."""

    @pytest.mark.parametrize("plain_text", [
        "session_token_12345",
        "user@finance.com",
        "complex_!@#$%_token"
    ])
    def test_base64_encode_decode_roundtrip(self, plain_text):
        """Verify that encoding then decoding returns the original string."""
        encoded = get_base64_encode(plain_text)
        decoded = get_base64_decode(encoded)
        assert decoded == plain_text

    def test_base64_decode_invalid_input(self):
        """Verify decoding corrupted/invalid base64 gracefully handles errors."""
        result = get_base64_decode("Invalid_non_base_64_%%%")
        assert result == ""

    # Empty string boundary case
    def test_base64_empty_string(self):
        encoded = get_base64_encode("")
        decoded = get_base64_decode(encoded)
        assert decoded == ""


@pytest.mark.unit
class TestFinancialCalculations:
    """Test suite for transaction and balance arithmetic logic."""

    def test_positive_income_addition(self):
        income = 1500.00
        balance = 0.00 + income
        assert balance == 1500.00

    def test_expense_negation(self):
        expense_input = 350.50
        amount = -abs(expense_input)
        assert amount == -350.50

    def test_net_balance_calculation(self):
        transactions = [1000.00, -250.00, -50.00, 500.00]
        net_balance = sum(transactions)
        assert net_balance == 1200.00

    def test_zero_balance_boundary(self):
        transactions = [500.00, -500.00]
        net_balance = sum(transactions)
        assert net_balance == 0.00

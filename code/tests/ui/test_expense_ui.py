"""Selenium E2E UI Automation Test Suite.
Tests End-to-End User Journeys:
1. User registration & authentication
2. Dashboard view & initial balance
3. Adding Income and verifying real-time balance update
4. Adding Expense and verifying balance deduction
5. Form input validation error handling
"""

import pytest
from pages.auth_page import AuthPage
from pages.dashboard_page import DashboardPage
from pages.statement_page import StatementPage


@pytest.mark.ui
@pytest.mark.smoke
class TestExpenseTrackerE2E:
    """End-to-End Test Suite for Expense Tracker."""

    def test_01_user_registration_and_login_flow(self, driver, unique_user):
        """Verify new user can register and access the dashboard."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)

        auth_page.login_or_register(unique_user["email"], unique_user["password"])

        # Verification: User should land on dashboard with initial balance
        greeting = dashboard_page.get_greeting_text()
        assert "Hello" in greeting
        balance = dashboard_page.get_account_balance()
        assert balance == 0.0

    def test_02_add_income_transaction(self, driver, unique_user):
        """Verify user can add income and dashboard balance increases correctly."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        statement_page = StatementPage(driver)

        # Authenticate
        auth_page.login_or_register(unique_user["email"], unique_user["password"])

        # Add Income 1000.00
        dashboard_page.click_add_statement()
        statement_page.add_income(1000.00, "Monthly Salary")

        # Verify balance updated to 1000.00
        updated_balance = dashboard_page.get_account_balance()
        assert updated_balance == 1000.00
        assert dashboard_page.get_recent_statements_count() >= 1

    def test_03_add_expense_transaction(self, driver, unique_user):
        """Verify adding expense deducts properly from the user balance."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        statement_page = StatementPage(driver)

        # Authenticate
        auth_page.login_or_register(unique_user["email"], unique_user["password"])

        # Add Income 500.00 first
        dashboard_page.click_add_statement()
        statement_page.add_income(500.00, "Freelance Gig")

        # Now add Expense 150.00
        dashboard_page.click_add_statement()
        statement_page.add_expense(150.00, "Office Supplies")

        # Verify net balance is 350.00 (500 - 150)
        net_balance = dashboard_page.get_account_balance()
        assert net_balance == 350.00

    def test_04_statement_input_validation(self, driver, unique_user):
        """Verify submitting empty amount keeps user on form without crashing."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        statement_page = StatementPage(driver)

        auth_page.login_or_register(unique_user["email"], unique_user["password"])
        dashboard_page.click_add_statement()

        # Submit without entering amount
        statement_page.click(statement_page.INCOME_BUTTON)

        # Verify browser remains on /new form due to client/server validation
        assert "/new" in driver.current_url

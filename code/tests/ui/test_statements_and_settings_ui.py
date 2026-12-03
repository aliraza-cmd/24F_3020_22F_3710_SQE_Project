"""Selenium E2E UI Tests for Statement Filtering, Edit/Delete CRUD, Settings, and Logout."""

import pytest
from selenium.webdriver.support import expected_conditions as EC
from pages.auth_page import AuthPage
from pages.dashboard_page import DashboardPage
from pages.statement_page import StatementPage
from pages.statements_history_page import StatementsHistoryPage
from pages.settings_page import SettingsPage


@pytest.mark.ui
@pytest.mark.regression
class TestStatementsAndSettingsUI:
    """End-to-End UI tests for statement history, CRUD updates, profile settings, and logout."""

    def test_05_filter_statements_by_income_and_expense(self, driver, unique_user):
        """Verify statements history page filters records accurately by Income and Expense."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        statement_page = StatementPage(driver)
        history_page = StatementsHistoryPage(driver)

        auth_page.login_or_register(unique_user["email"], unique_user["password"])

        dashboard_page.click_add_statement()
        statement_page.add_income(1200.00, "Bonus Payout")
        dashboard_page.click_add_statement()
        statement_page.add_expense(300.00, "Internet Bill")

        dashboard_page.click_view_statements()
        assert history_page.get_statements_count() == 2

        history_page.filter_by_type("income")
        history_page.wait.until(EC.url_contains("t=income"))
        assert history_page.get_statement_descriptions() == ["Bonus Payout"]

        history_page.filter_by_type("expense")
        history_page.wait.until(EC.url_contains("t=expense"))
        assert history_page.get_statement_descriptions() == ["Internet Bill"]

    def test_06_edit_and_delete_statement_from_dashboard(self, driver, unique_user):
        """Verify editing an existing statement updates balance and deleting removes it."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        statement_page = StatementPage(driver)

        auth_page.login_or_register(unique_user["email"], unique_user["password"])

        dashboard_page.click_add_statement()
        statement_page.add_income(800.00, "Initial Deposit")
        assert dashboard_page.get_account_balance() == 800.00

        # Open statement and change it to an expense of 200.00
        dashboard_page.click_first_statement()
        statement_page.update_as_expense(200.00, "Converted Expense")
        statement_page.click_back_home()
        assert dashboard_page.get_account_balance() == -200.00

        # Delete statement and verify balance returns to 0.0
        dashboard_page.click_first_statement()
        statement_page.delete_statement()
        assert dashboard_page.get_account_balance() == 0.0

    def test_07_update_profile_name_and_logout(self, driver, unique_user):
        """Verify updating display name reflects on dashboard and logout redirects to /auth."""
        auth_page = AuthPage(driver)
        dashboard_page = DashboardPage(driver)
        settings_page = SettingsPage(driver)

        auth_page.login_or_register(unique_user["email"], unique_user["password"])
        dashboard_page.click_settings()

        settings_page.update_display_name("Ali Asif Updated")
        assert "Name was changed successfully" in settings_page.get_flash_message_text()

        settings_page.click_back_home()
        assert "Ali Asif Updated" in dashboard_page.get_greeting_text()

        dashboard_page.click_settings()
        settings_page.click_logout()
        settings_page.wait.until(EC.url_contains("/auth"))
        assert "/auth" in driver.current_url

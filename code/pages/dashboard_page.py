"""DashboardPage: Page Object representing the main user dashboard.
Encapsulates account balance verification and navigation actions.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from framework.config import BASE_URL


class DashboardPage(BasePage):
    """Page object for user overview and balance dashboard."""

    # Locators
    GREETING = (By.ID, "name")
    BALANCE_NUMBER = (By.ID, "num")
    ADD_STATEMENT_LINK = (By.XPATH, "//a[contains(text(), 'Add statement')]")
    VIEW_STATEMENTS_LINK = (By.XPATH, "//a[contains(text(), 'View statements')]")
    SETTINGS_LINK = (By.XPATH, "//a[contains(text(), 'Settings')]")
    RECENT_STATEMENTS = (By.CSS_SELECTOR, "#statements .statement")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = f"{BASE_URL}/"

    def navigate(self):
        """Navigate directly to root dashboard."""
        self.navigate_to(self.url)
        return self

    def get_greeting_text(self) -> str:
        """Get greeting text (e.g., 'Hello, John')."""
        return self.get_text(self.GREETING)

    def get_account_balance(self) -> float:
        """Parse numerical balance displayed on dashboard."""
        text = self.get_text(self.BALANCE_NUMBER).strip()
        return float(text)

    def click_add_statement(self):
        """Click 'Add statement' button to navigate to transaction form."""
        self.click(self.ADD_STATEMENT_LINK)

    def click_view_statements(self):
        """Click 'View statements' button to navigate to statement history."""
        self.click(self.VIEW_STATEMENTS_LINK)

    def click_settings(self):
        """Click 'Settings' button to navigate to user settings."""
        self.click(self.SETTINGS_LINK)

    def click_first_statement(self):
        """Click the most recent statement card to view/edit details."""
        self.click(self.RECENT_STATEMENTS)

    def get_recent_statements_count(self) -> int:
        """Count statement cards visible on recent section."""
        elements = self.driver.find_elements(*self.RECENT_STATEMENTS)
        return len(elements)

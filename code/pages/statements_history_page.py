"""StatementsHistoryPage: Page Object for viewing and filtering transaction history (/statements)."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from framework.config import BASE_URL


class StatementsHistoryPage(BasePage):
    """Page object for the Statements History & Filtering view."""

    FILTER_SELECT = (By.ID, "type")
    STATEMENT_CARDS = (By.CSS_SELECTOR, "#statements .statement")
    STATEMENT_DESCS = (By.CSS_SELECTOR, "#statements .statement .desc")
    BACK_LINK = (By.XPATH, "//a[contains(text(), 'Back to Home')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = f"{BASE_URL}/statements"

    def navigate(self):
        """Navigate directly to statements history."""
        self.navigate_to(self.url)
        return self

    def filter_by_type(self, value: str):
        """Filter statements via dropdown ('income' or 'expense')."""
        dropdown = self.find_visible(self.FILTER_SELECT)
        Select(dropdown).select_by_value(value)

    def get_statement_descriptions(self) -> list[str]:
        """Return list of all displayed statement descriptions."""
        self.find(self.FILTER_SELECT)
        elements = self.driver.find_elements(*self.STATEMENT_DESCS)
        return [el.text.strip() for el in elements]

    def get_statements_count(self) -> int:
        """Count visible statement items."""
        return len(self.driver.find_elements(*self.STATEMENT_CARDS))

    def click_back_home(self):
        """Return to dashboard."""
        self.click(self.BACK_LINK)

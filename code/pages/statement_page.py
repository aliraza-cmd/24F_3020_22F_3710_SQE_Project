"""StatementPage: Page Object representing Transaction Entry (/new).
Encapsulates amount, description, date inputs, and Income/Expense submission.
"""

import datetime
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from framework.config import BASE_URL


class StatementPage(BasePage):
    """Page object for creating new Income or Expense statements."""

    # Locators
    AMOUNT_INPUT = (By.NAME, "amount")
    DESCRIPTION_INPUT = (By.NAME, "description")
    DATETIME_INPUT = (By.NAME, "datetime_data")
    INCOME_BUTTON = (By.NAME, "income")
    EXPENSE_BUTTON = (By.NAME, "expense")
    DELETE_BUTTON = (By.NAME, "delete_statement")
    BACK_LINK = (By.XPATH, "//a[contains(text(), 'Back to Home')]")
    FLASH_MESSAGE = (By.CLASS_NAME, "msg")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = f"{BASE_URL}/new"

    def navigate(self):
        """Navigate to add statement form."""
        self.navigate_to(self.url)
        return self

    def enter_amount(self, amount: float):
        """Enter amount."""
        self.send_keys(self.AMOUNT_INPUT, str(amount))
        return self

    def enter_description(self, description: str):
        """Enter description."""
        self.send_keys(self.DESCRIPTION_INPUT, description)
        return self

    def set_datetime(self):
        """Set datetime-local field with current ISO timestamp."""
        now_str = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")
        self.driver.execute_script(
            f"document.querySelector('input[name=\"datetime_data\"]').value = '{now_str}';"
        )
        return self

    def add_income(self, amount: float, description: str):
        """Add positive transaction (Income)."""
        self.enter_amount(amount)
        self.enter_description(description)
        self.set_datetime()
        self.click(self.INCOME_BUTTON)

    def add_expense(self, amount: float, description: str):
        """Add negative transaction (Expense)."""
        self.enter_amount(amount)
        self.enter_description(description)
        self.set_datetime()
        self.click(self.EXPENSE_BUTTON)

    def update_as_expense(self, amount: float, description: str):
        """Update an existing statement as an expense."""
        self.enter_amount(amount)
        self.enter_description(description)
        self.click(self.EXPENSE_BUTTON)
        self.find_visible(self.FLASH_MESSAGE)

    def delete_statement(self):
        """Delete the currently opened statement."""
        self.click(self.DELETE_BUTTON)

    def click_back_home(self):
        """Return to dashboard."""
        self.click(self.BACK_LINK)

"""SettingsPage: Page Object for user profile settings and logout (/settings)."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from framework.config import BASE_URL


class SettingsPage(BasePage):
    """Page object for user settings, profile updates, and logout."""

    NAME_INPUT = (By.NAME, "name")
    UPDATE_NAME_BUTTON = (By.NAME, "update_name")
    LOGOUT_BUTTON = (By.XPATH, "//input[@value='Logout']")
    FLASH_MESSAGE = (By.CLASS_NAME, "msg")
    BACK_LINK = (By.XPATH, "//a[contains(text(), 'Back to Home')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = f"{BASE_URL}/settings/"

    def navigate(self):
        """Navigate directly to settings page."""
        self.navigate_to(self.url)
        return self

    def update_display_name(self, new_name: str):
        """Update the user's display name."""
        self.send_keys(self.NAME_INPUT, new_name)
        self.click(self.UPDATE_NAME_BUTTON)

    def get_flash_message_text(self) -> str:
        """Return visible flash alert message."""
        return self.get_text(self.FLASH_MESSAGE)

    def click_logout(self):
        """Log out from the current session."""
        self.click(self.LOGOUT_BUTTON)

    def click_back_home(self):
        """Return to dashboard."""
        self.click(self.BACK_LINK)

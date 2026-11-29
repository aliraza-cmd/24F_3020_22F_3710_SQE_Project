"""AuthPage: Page Object representing Authentication (Login and Registration).
Encapsulates all locators and user interactions for /auth.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from framework.config import BASE_URL


class AuthPage(BasePage):
    """Page object for login and user registration."""

    # Locators
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.XPATH, "//input[@type='submit']")
    FLASH_MESSAGE = (By.CLASS_NAME, "msg")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = f"{BASE_URL}/auth"

    def navigate(self):
        """Navigate to authentication page."""
        self.navigate_to(self.url)
        return self

    def enter_email(self, email: str):
        """Type email into email field."""
        self.send_keys(self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password: str):
        """Type password into password field."""
        self.send_keys(self.PASSWORD_INPUT, password)
        return self

    def submit(self):
        """Click submit button."""
        self.click(self.SUBMIT_BUTTON)

    def login_or_register(self, email: str, password: str):
        """Authenticates user. If new user, creates account and then logs in."""
        self.navigate()
        self.enter_email(email)
        self.enter_password(password)
        self.submit()

        # If redirected back to /auth with registration flash, submit login credentials
        if "/auth" in self.driver.current_url:
            self.enter_email(email)
            self.enter_password(password)
            self.submit()

    def get_flash_message_text(self) -> str:
        """Read text of flash notification if present."""
        return self.get_text(self.FLASH_MESSAGE)

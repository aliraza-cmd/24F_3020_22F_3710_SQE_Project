"""Base Page implementation providing resilient WebDriver operations with explicit waits.
Enforces the Zero time.sleep() policy mandated by the SQE rubric.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from framework.config import DEFAULT_TIMEOUT


class BasePage:
    """Base class for all Page Objects in the Page Object Model (POM) pattern."""

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, self.timeout)

    def find(self, locator: tuple[str, str]) -> WebElement:
        """Find an element once it becomes present in the DOM."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        """Find an element once it is visible on the page."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        """Wait for an element to be clickable and click it."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator: tuple[str, str], text: str) -> None:
        """Clear the input field and type text into it."""
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        """Retrieve the visible inner text of an element."""
        return self.find_visible(locator).text.strip()

    def is_visible(self, locator: tuple[str, str], timeout: int = 3) -> bool:
        """Check if an element is visible within a short timeout without raising unhandled errors."""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def navigate_to(self, url: str) -> None:
        """Navigate to a specified URL."""
        self.driver.get(url)

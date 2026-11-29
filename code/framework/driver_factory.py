"""Driver Factory implements the factory design pattern to instantiate and configure selenium WebDriver instances (Chrome/firefox)."""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from framework.config import BROWSER, HEADLESS


class DriverFactory:
    """Factory class to generate configured WebDriver instances."""

    @staticmethod
    def get_driver(browser_name: str = None, headless: bool = None) -> webdriver.Remote:
        browser = (browser_name or BROWSER).lower()
        is_headless = HEADLESS if headless is None else headless

        if browser == "chrome":
            options = ChromeOptions()
            if is_headless:
                options.add_argument("--headless=new")  # Background me bina window k run krne k liye
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")  # Standard desktop resolution
            options.add_argument("--disable-notifications")

            driver = webdriver.Chrome(options=options)
            driver.set_page_load_timeout(30)
            return driver

        elif browser == "firefox":
            options = FirefoxOptions()
            if is_headless:
                options.add_argument("-headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")

            driver = webdriver.Firefox(options=options)
            driver.set_page_load_timeout(30)
            return driver

        else:
            raise ValueError(f"Unsupported browser: '{browser}'. Supported: 'chrome', 'firefox'.")

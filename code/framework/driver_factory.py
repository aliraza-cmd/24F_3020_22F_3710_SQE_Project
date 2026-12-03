"""Driver Factory implements the factory design pattern to instantiate and configure selenium WebDriver instances (Chrome/firefox)."""

from pathlib import Path
import shutil

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from framework.config import BROWSER, HEADLESS


def _find_cached_chromedriver() -> str | None:
    """Return path to an existing local chromedriver binary if available."""
    on_path = shutil.which("chromedriver")
    if on_path:
        return on_path

    cache_root = Path.home() / ".cache" / "selenium" / "chromedriver"
    if cache_root.exists():
        candidates = sorted(cache_root.rglob("chromedriver*"), reverse=True)
        for candidate in candidates:
            if candidate.is_file() and candidate.name in {"chromedriver", "chromedriver.exe"}:
                return str(candidate)
    return None


class DriverFactory:
    """Factory class to generate configured WebDriver instances."""

    @staticmethod
    def get_driver(browser_name: str = None, headless: bool = None) -> webdriver.Remote:
        browser = (browser_name or BROWSER).lower()
        is_headless = HEADLESS if headless is None else headless

        if browser == "chrome":
            options = ChromeOptions()
            if is_headless:
                options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-notifications")

            driver_path = _find_cached_chromedriver()
            if driver_path:
                driver = webdriver.Chrome(service=ChromeService(executable_path=driver_path), options=options)
            else:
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

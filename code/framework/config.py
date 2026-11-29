import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

# Ensure report directory exists
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

# Application URL
BASE_URL = os.getenv("TEST_BASE_URL", "http://127.0.0.1:5000")

# Browser Configuration
BROWSER = os.getenv("TEST_BROWSER", "chrome").lower()

# Headless mode
HEADLESS = os.getenv("TEST_HEADLESS", "true").lower() in ["true", "1", "yes"]

DEFAULT_TIMEOUT = int(os.getenv("TEST_TIMEOUT", "10"))
POLL_FREQUENCY = 0.5

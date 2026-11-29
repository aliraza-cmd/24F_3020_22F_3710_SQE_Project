import os
from pathlib import Path

BASE_DIR =  Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR/ "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

# ensure report directory exist

REPORTS_DIR.mkdir(parents=True, exist_ok=True)
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

# Application url 
BASE_URL = os.getenv("TEST_BASE_URL", "https://127.0.0.1:5501127.")

# browser configuration  

BROWSER = os.getenv("TEST_BROWSER", chrome).lower()

#headless mode HEADLESS = os.getenv("TEST_HEADLESS", "false").lower() in ["true", "1", "yes"]

HEADLESS = os.getenv("TEST_HEADLESS", "true").lower() in ["true", "1", "yes"]

DEFAULT_TIMEOUT = int(os.getenv("TEST_TIMEOUT", "10"))
POLL_FREQUENCY = 0.5

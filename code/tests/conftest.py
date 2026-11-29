import sys, time, pytest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from framework.driver_factory import DriverFactory

@pytest.fixture(scope="function")
def driver():

    driver_instance = DriverFactory.get_driver()
    driver_instance.maximize_window()
    yield driver_instance

    try:
        driver_instance.quit()
    except Exception:
        pass

@pytest.fixture
def unique_user():
    """generate unique user credentials fr test runs. """
    suffix = int(int.time()*100) % 1000000
    email = f"user_{suffix}@testfinance.com"
    password = f"SecurePass_{suffix}"
    name = f"User{suffix}"
    return {"email" : email, "password" : password, "name" : name}
"""Shared pytest fixtures for Selenium WebDriver, auto-managed test server, and test users."""

import socket
import sys
import threading
import uuid
from pathlib import Path
from urllib.parse import urlparse

import pytest
from werkzeug.serving import make_server

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from framework.config import BASE_URL
from framework.driver_factory import DriverFactory


def _is_server_listening(host: str, port: int) -> bool:
    """Return True if a TCP server is accepting connections at host:port."""
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except OSError:
        return False


@pytest.fixture(scope="session")
def ensure_app_server():
    """Start the local Flask app in a background thread for UI tests if not already running."""
    parsed = urlparse(BASE_URL)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 5000

    if host not in {"127.0.0.1", "localhost"} or _is_server_listening(host, port):
        yield
        return

    from main import app

    server = make_server(host, port, app, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        yield
    finally:
        server.shutdown()


@pytest.fixture(scope="function")
def driver(ensure_app_server):
    """Provide an isolated WebDriver instance per test function and quit cleanly."""
    driver_instance = DriverFactory.get_driver()
    driver_instance.maximize_window()
    yield driver_instance

    try:
        driver_instance.quit()
    except Exception:
        pass


@pytest.fixture
def unique_user():
    """Generate unique user credentials for isolated test runs."""
    suffix = uuid.uuid4().hex[:8]
    email = f"user_{suffix}@testfinance.com"
    password = f"SecurePass_{suffix}"
    name = f"User{suffix}"
    return {"email": email, "password": password, "name": name}

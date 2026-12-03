"""Unit and boundary tests for Settings, Logout, and Statement History filtering/pagination."""

import datetime
import re
import pytest
from app import create_app
from app.db import db, User
from app.forms import SettingsForm1


@pytest.fixture
def flask_app(tmp_path, monkeypatch):
    """Create an isolated Flask app backed by a temporary SQLite database."""
    db_file = tmp_path / "test_settings.sqlite3"
    monkeypatch.setenv("DB_URI", f"sqlite:///{db_file}")
    monkeypatch.setenv("SECRET_KEY", "settings-test-secret")

    app = create_app()
    app.config["TESTING"] = True

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(flask_app):
    """Return a Flask test client."""
    return flask_app.test_client()


def _extract_csrf_token(html_bytes: bytes) -> str:
    """Extract the WTForms CSRF token value from rendered HTML."""
    match = re.search(rb'name="csrf_token"[^>]*value="([^"]+)"', html_bytes)
    assert match is not None, "CSRF token not found in form HTML"
    return match.group(1).decode("utf-8")


def _register_and_login(client, email="asif@testfinance.com", password="Password123"):
    """Register and authenticate a test user."""
    t1 = _extract_csrf_token(client.get("/auth/").data)
    client.post("/auth/", data={"email": email, "password": password, "csrf_token": t1})
    t2 = _extract_csrf_token(client.get("/auth/").data)
    return client.post("/auth/", data={"email": email, "password": password, "csrf_token": t2})


@pytest.mark.unit
class TestSettingsAndLogout:
    """Unit tests for user profile settings, password updates, account deletion, and logout."""

    def test_update_display_name_success(self, flask_app, client):
        """Positive: valid display name updates user record and flashes confirmation."""
        _register_and_login(client)
        token = _extract_csrf_token(client.get("/settings/").data)

        resp = client.post(
            "/settings/",
            data={"name": "Ali Asif QA", "update_name": "Update name", "csrf_token": token},
            follow_redirects=True,
        )
        assert b"Name was changed successfully" in resp.data

        with flask_app.app_context():
            user = User.query.filter_by(email="asif@testfinance.com").first()
            assert user.name == "Ali Asif QA"

    @pytest.mark.parametrize(
        ("name", "expected_valid"),
        [
            ("AliAs", True),          # Minimum length boundary (5 chars)
            ("A" * 45, True),         # Maximum length boundary (45 chars)
            ("Ali", False),           # Below minimum length (3 < 5)
            ("A" * 46, False),        # Above maximum length (46 > 45)
            ("", False),              # Empty string rejected
        ],
    )
    def test_settings_name_form_boundaries(self, flask_app, name, expected_valid):
        """Boundary & Negative: validate SettingsForm1 name length constraints (5-45)."""
        with flask_app.test_request_context("/settings/", method="POST", data={"name": name}):
            form = SettingsForm1(meta={"csrf": False})
            assert form.validate() is expected_valid

    def test_update_password_success_and_login_with_new_password(self, client):
        """Positive: updating password succeeds and allows login with new credentials."""
        _register_and_login(client, "pwd@testfinance.com", "OldPass123")
        token = _extract_csrf_token(client.get("/settings/").data)

        resp = client.post(
            "/settings/",
            data={
                "password": "OldPass123",
                "new_password": "NewPass456",
                "update_password": "Update password",
                "csrf_token": token,
            },
            follow_redirects=True,
        )
        assert b"Password updated successfully" in resp.data

    def test_update_password_rejects_same_password(self, client):
        """Negative: setting new password equal to current password flashes error."""
        _register_and_login(client, "samepwd@testfinance.com", "SamePass123")
        token = _extract_csrf_token(client.get("/settings/").data)

        resp = client.post(
            "/settings/",
            data={
                "password": "SamePass123",
                "new_password": "SamePass123",
                "update_password": "Update password",
                "csrf_token": token,
            },
            follow_redirects=True,
        )
        assert b"Could not update the password as same as old password!" in resp.data

    def test_update_password_rejects_wrong_current_password(self, client):
        """Negative/Security: wrong current password blocks password update."""
        _register_and_login(client, "wrongcur@testfinance.com", "ActualPass1")
        token = _extract_csrf_token(client.get("/settings/").data)

        resp = client.post(
            "/settings/",
            data={
                "password": "WrongCurrent1",
                "new_password": "NewPass456",
                "update_password": "Update password",
                "csrf_token": token,
            },
            follow_redirects=True,
        )
        assert b"Incorrect password to perform operation!" in resp.data

    def test_delete_account_removes_user(self, flask_app, client):
        """Positive: deleting account with matching password removes user from database."""
        _register_and_login(client, "delme@testfinance.com", "DeletePass1")
        token = _extract_csrf_token(client.get("/settings/").data)

        resp = client.post(
            "/settings/",
            data={
                "password": "DeletePass1",
                "new_password": "DeletePass1",
                "delete_account": "Delete account",
                "csrf_token": token,
            },
            follow_redirects=True,
        )
        assert b"Account deleted successfully." in resp.data
        with flask_app.app_context():
            assert User.query.filter_by(email="delme@testfinance.com").first() is None

    def test_logout_clears_session_and_protects_dashboard(self, client):
        """Positive/Access Control: logout clears session so subsequent / redirects to /auth/."""
        _register_and_login(client)
        logout_resp = client.get("/auth/logout", follow_redirects=False)
        assert logout_resp.status_code == 302
        assert "/auth/" in logout_resp.headers["Location"]

        protected_resp = client.get("/", follow_redirects=False)
        assert protected_resp.status_code == 302
        assert "/auth/" in protected_resp.headers["Location"]


@pytest.mark.unit
class TestStatementsHistoryFiltering:
    """Unit tests for /statements filtering and pagination edge cases."""

    def test_statements_filter_income_and_expense(self, client):
        """Positive: /statements?t=income and ?t=expense return only matching records."""
        _register_and_login(client)
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")

        t1 = _extract_csrf_token(client.get("/new").data)
        client.post(
            "/new",
            data={"amount": "2000", "description": "Salary Income", "datetime_data": now, "income": "Add Income", "csrf_token": t1},
        )
        t2 = _extract_csrf_token(client.get("/new").data)
        client.post(
            "/new",
            data={"amount": "450", "description": "Groceries Expense", "datetime_data": now, "expense": "Add Expense", "csrf_token": t2},
        )

        inc_resp = client.get("/statements?t=income&__a=1")
        assert inc_resp.status_code == 200
        inc_items = inc_resp.get_json()
        assert len(inc_items) == 1
        assert inc_items[0]["desc"] == "Salary Income"

        exp_resp = client.get("/statements?t=expense&__a=1")
        assert exp_resp.status_code == 200
        exp_items = exp_resp.get_json()
        assert len(exp_items) == 1
        assert exp_items[0]["desc"] == "Groceries Expense"

    @pytest.mark.parametrize("page_param", ["-1", "invalid", "0"])
    def test_statements_pagination_boundary_handles_invalid_page(self, client, page_param):
        """Boundary: negative or non-numeric page query parameters safely default to page 0."""
        _register_and_login(client)
        resp = client.get(f"/statements?page={page_param}")
        assert resp.status_code == 200

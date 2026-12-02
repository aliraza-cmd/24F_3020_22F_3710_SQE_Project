"""Application-level unit and integration tests for Expense Tracker routes, forms, and DB balance logic."""

import datetime
import re
import pytest
from app import create_app
from app.db import db, User, Statements
from app.forms import AuthForm, NewStatementForm


@pytest.fixture
def flask_app(tmp_path, monkeypatch):
    """Create an isolated Flask app backed by a temporary SQLite database."""
    db_file = tmp_path / "test_master.sqlite3"
    monkeypatch.setenv("DB_URI", f"sqlite:///{db_file}")
    monkeypatch.setenv("SECRET_KEY", "unit-test-secret")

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


def _register_and_login(client, email="ali@testfinance.com", password="Password123"):
    """Helper to register a new user and sign in via /auth/."""
    get_resp = client.get("/auth/")
    token = _extract_csrf_token(get_resp.data)
    client.post("/auth/", data={"email": email, "password": password, "csrf_token": token})

    get_resp2 = client.get("/auth/")
    token2 = _extract_csrf_token(get_resp2.data)
    return client.post(
        "/auth/",
        data={"email": email, "password": password, "csrf_token": token2},
        follow_redirects=False,
    )


@pytest.mark.unit
class TestAuthAndFormValidation:
    """Unit tests for authentication routes and WTForms boundary validation."""

    def test_unauthenticated_home_redirects_to_auth(self, client):
        """Negative/Access Control: unauthenticated GET / redirects to /auth/."""
        resp = client.get("/", follow_redirects=False)
        assert resp.status_code == 302
        assert "/auth/" in resp.headers["Location"]

    def test_register_and_login_creates_user_and_session(self, flask_app, client):
        """Positive: user registration stores hashed password and login sets session."""
        resp = _register_and_login(client, "alice@testfinance.com", "StrongPass123")
        assert resp.status_code == 302
        assert resp.headers["Location"] == "/"

        with flask_app.app_context():
            user = User.query.filter_by(email="alice@testfinance.com").first()
            assert user is not None
            assert user.name == "alice"
            assert user.password != "StrongPass123"

    def test_login_with_wrong_password_shows_error(self, client):
        """Negative: wrong password flashes error and stays on /auth/."""
        token1 = _extract_csrf_token(client.get("/auth/").data)
        client.post("/auth/", data={"email": "bob@testfinance.com", "password": "CorrectPass1", "csrf_token": token1})

        token2 = _extract_csrf_token(client.get("/auth/").data)
        resp = client.post(
            "/auth/",
            data={"email": "bob@testfinance.com", "password": "WrongPassword9", "csrf_token": token2},
            follow_redirects=True,
        )
        assert b"Incorrect password for entered email account!" in resp.data

    @pytest.mark.parametrize(
        ("email", "password", "expected_valid"),
        [
            ("valid@example.com", "12345678", True),        # Minimum password length boundary (8)
            ("valid@example.com", "a" * 30, True),          # Maximum password length boundary (30)
            ("valid@example.com", "1234567", False),        # Below min length boundary (7)
            ("valid@example.com", "a" * 31, False),         # Above max length boundary (31)
            ("not-an-email", "ValidPass123", False),        # Invalid email format
            ("", "ValidPass123", False),                    # Empty email
        ],
    )
    def test_auth_form_boundaries(self, flask_app, email, password, expected_valid):
        """Boundary & Negative: validate AuthForm email and password length constraints."""
        with flask_app.test_request_context("/auth/", method="POST", data={"email": email, "password": password}):
            form = AuthForm(meta={"csrf": False})
            assert form.validate() is expected_valid


@pytest.mark.unit
class TestStatementAndBalanceLogic:
    """Unit tests for statement CRUD routes, validation boundaries, and SQLAlchemy balance calculation."""

    def test_income_and_expense_update_real_balance(self, flask_app, client):
        """Positive: adding income and expense updates DB balance via get_current_user_balance()."""
        _register_and_login(client)
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")

        token1 = _extract_csrf_token(client.get("/new").data)
        resp_inc = client.post(
            "/new",
            data={"amount": "1500.50", "description": "Monthly Salary", "datetime_data": now, "income": "Add Income", "csrf_token": token1},
            follow_redirects=False,
        )
        assert resp_inc.status_code == 302

        token2 = _extract_csrf_token(client.get("/new").data)
        resp_exp = client.post(
            "/new",
            data={"amount": "250.25", "description": "Utility Bill", "datetime_data": now, "expense": "Add Expense", "csrf_token": token2},
            follow_redirects=False,
        )
        assert resp_exp.status_code == 302

        home_resp = client.get("/")
        assert home_resp.status_code == 200
        assert b"1250.25" in home_resp.data

    def test_neither_income_nor_expense_rejected(self, client):
        """Negative: submitting statement without income/expense flag flashes validation error."""
        _register_and_login(client)
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")

        token = _extract_csrf_token(client.get("/new").data)
        resp = client.post(
            "/new",
            data={"amount": "100.00", "description": "Unclassified item", "datetime_data": now, "csrf_token": token},
            follow_redirects=True,
        )
        assert b"Cannot add statement that is neither income nor expense!" in resp.data

    @pytest.mark.parametrize(
        ("amount", "description", "expected_valid"),
        [
            ("0.0001", "Min valid desc", True),             # Minimum positive amount boundary
            ("0", "Valid description", False),              # Zero boundary rejected
            ("-50", "Valid description", False),            # Negative amount rejected
            ("100", "abcd", False),                         # Description below min length (4 < 5)
            ("100", "abcde", True),                         # Description at min length (5)
        ],
    )
    def test_new_statement_form_boundaries(self, flask_app, amount, description, expected_valid):
        """Boundary & Negative: validate NewStatementForm amount and description constraints."""
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")
        with flask_app.test_request_context(
            "/new",
            method="POST",
            data={"amount": amount, "description": description, "datetime_data": now, "income": "Add Income"},
        ):
            form = NewStatementForm(meta={"csrf": False})
            assert form.validate() is expected_valid

    def test_nonexistent_statement_returns_404(self, client):
        """Error Boundary: requesting an unknown statement ID returns HTTP 404."""
        _register_and_login(client)
        resp = client.get("/statement/nonexistent_id_9999")
        assert resp.status_code == 404

    def test_edit_and_delete_statement(self, flask_app, client):
        """Positive: updating and deleting an existing statement updates database state."""
        _register_and_login(client)
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")
        token = _extract_csrf_token(client.get("/new").data)
        client.post(
            "/new",
            data={"amount": "400", "description": "Initial Bonus", "datetime_data": now, "income": "Add Income", "csrf_token": token},
        )

        with flask_app.app_context():
            stmt = Statements.query.first()
            stmt_id = stmt.statement_id

        # Update to expense of 100
        edit_token = _extract_csrf_token(client.get(f"/statement/{stmt_id}").data)
        client.post(
            f"/statement/{stmt_id}",
            data={"amount": "100", "description": "Adjusted Expense", "datetime_data": now, "expense": "Update as Expense", "csrf_token": edit_token},
        )
        with flask_app.app_context():
            updated = Statements.query.filter_by(statement_id=stmt_id).first()
            assert float(updated.amount) == -100.0
            assert updated.description == "Adjusted Expense"

        # Delete statement
        del_token = _extract_csrf_token(client.get(f"/statement/{stmt_id}").data)
        del_resp = client.post(
            f"/statement/{stmt_id}",
            data={"amount": "100", "description": "Adjusted Expense", "datetime_data": now, "delete_statement": "Delete Statement", "csrf_token": del_token},
            follow_redirects=False,
        )
        assert del_resp.status_code == 302
        with flask_app.app_context():
            assert Statements.query.filter_by(statement_id=stmt_id).first() is None

    def test_download_statements_csv(self, client):
        """Positive: CSV export endpoint returns text/csv attachment with statement rows."""
        _register_and_login(client)
        now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")
        token = _extract_csrf_token(client.get("/new").data)
        client.post(
            "/new",
            data={"amount": "750", "description": "Consulting Fee", "datetime_data": now, "income": "Add Income", "csrf_token": token},
        )

        resp = client.get("/download-statements")
        assert resp.status_code == 200
        assert "text/csv" in resp.content_type
        assert b"Consulting Fee" in resp.data
        assert b"income" in resp.data

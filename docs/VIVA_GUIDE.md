# Viva Defense Guide — 50/50 Division of Work

* **Project**: Automated Unit & Selenium UI Test Framework for FinTech Expense Tracker
* **Team Members**: **Ali Asif** (`@Ali199012`) & **Ali Raza** (`@aliraza-cmd`)

---

## 1. Equal Division of Responsibilities (Who Explains What in Viva)

### Ali Raza (`@aliraza-cmd`) — Core Framework, App Setup, Auth/Transaction UI & CI
* Integrated the Flask Expense Tracker app (`code/app/`) and localized currency to PKR (`Rs.`).
* Built `code/framework/config.py` and `DriverFactory` (`code/framework/driver_factory.py`) supporting Chrome/Firefox headless & headed execution.
* Built `BasePage` (`code/pages/base_page.py` with `WebDriverWait` and zero `time.sleep()`) plus `AuthPage`, `DashboardPage`, and `StatementPage`.
* Wrote utility & arithmetic unit tests (`code/tests/unit_tests/test_expense_logic.py` — 15 tests) and core Auth/Income/Expense Selenium tests (`code/tests/ui/test_expense_ui.py` — 4 tests).
* Configured GitHub Actions CI pipeline (`.github/workflows/sqe_pipeline.yml`).

### Ali Asif (`@Ali199012`) — App-Level Unit Testing, Settings/History POM & E2E Tests, Documentation
* Built isolated SQLite Flask test harness & route/WTForms/DB unit tests (`code/tests/unit_tests/test_app_logic.py` — 19 tests).
* Built Settings, Password Update, Account Deletion, Logout & Statement Filtering unit tests (`code/tests/unit_tests/test_settings_and_filters.py` — 15 tests).
* Extended the Page Object Model with `StatementsHistoryPage` (`code/pages/statements_history_page.py`) and `SettingsPage` (`code/pages/settings_page.py`) plus update/delete/settings actions on `DashboardPage` and `StatementPage`.
* Wrote Selenium E2E UI tests for statement filtering, statement edit/delete CRUD, profile name update, and logout (`code/tests/ui/test_statements_and_settings_ui.py` — 3 tests).
* Authored project `README.md`, GitHub issue template (`.github/ISSUE_TEMPLATE/task_issue.md`), and collaboration documentation (`docs/GITHUB_COLLABORATION.md`).

---

## 2. Ali Asif's Viva Questions & Crisp Answers

### Q1: How did you test Flask routes and forms without polluting the real database?
> **Answer**:  
> *"In `test_app_logic.py` and `test_settings_and_filters.py`, I wrote a pytest fixture (`flask_app`) using `tmp_path` and `monkeypatch.setenv('DB_URI', ...)` so each test gets a brand-new temporary SQLite database. After the test finishes, `db.drop_all()` tears it down cleanly. I also extract real WTForms CSRF tokens from the rendered HTML using `_extract_csrf_token()` so our tests exercise the actual CSRF-protected endpoints."*

### Q2: Give examples of Positive, Negative, and Boundary cases you wrote.
> **Answer**:  
> * **Positive**: *"Adding Rs. 1500.50 income and Rs. 250.25 expense via `POST /new` and verifying the dashboard balance renders `1250.25`; editing/deleting a statement; downloading CSV via `/download-statements`; updating display name and password."*
> * **Negative**: *"Wrong login password, submitting a statement without Income/Expense selected, entering an incorrect current password in Settings, or trying to set the new password equal to the old password."*
> * **Boundary (BVA)**: *"Using `@pytest.mark.parametrize`, I tested `AuthForm` password boundaries (7, 8, 30, 31 chars), `SettingsForm1` name boundaries (3, 5, 45, 46 chars), `NewStatementForm` amount boundaries (`0.0001`, `0`, `-50`) and description boundaries (4 vs 5 chars), `404` on unknown statement IDs, and invalid pagination params (`?page=-1`, `?page=invalid`)."*

### Q3: Explain your Page Objects and Selenium UI tests.
> **Answer**:  
> *"Following our POM pattern, I kept all locators and browser actions inside `StatementsHistoryPage` and `SettingsPage` (inheriting explicit `WebDriverWait` helpers from `BasePage`) and kept only `assert` statements in `test_statements_and_settings_ui.py`:*  
> * *`test_05` logs income & expense, opens `/statements`, selects `income` and `expense` in the `#type` dropdown, and verifies filtered descriptions.*  
> * *`test_06` opens an existing statement from the dashboard, updates it from Rs. 800 income to Rs. 200 expense, verifies balance becomes `-200.0`, then deletes it and verifies balance resets to `0.0`.*  
> * *`test_07` updates the user's display name in `/settings/`, verifies the dashboard greeting updates, then logs out and asserts redirect to `/auth`."*

---

## 3. Ali Raza's Viva Questions & Crisp Answers

### Q1: Why did you use the Page Object Model (POM) and `BasePage`?
> **Answer**:  
> *"POM separates page locators and browser actions (`code/pages/`) from test assertions (`code/tests/ui/`). All page classes inherit from `BasePage`, which wraps Selenium's `WebDriverWait` and `expected_conditions` so we never use `time.sleep()`. If a UI button locator changes later, we update it in one page class instead of fixing every test."*

### Q2: How does `DriverFactory` make the framework scalable?
> **Answer**:  
> *"`DriverFactory` (`code/framework/driver_factory.py`) uses the Factory Pattern to create Chrome or Firefox drivers in either headless or visible mode using environment variables (`TEST_BROWSER`, `TEST_HEADLESS`) defined in `config.py`. This lets the same test suite run locally with a visible browser and in GitHub Actions with headless Chrome."*

### Q3: How do you handle test isolation and running UI tests smoothly?
> **Answer**:  
> *"In `code/tests/conftest.py`, each test gets a fresh browser instance (`driver` fixture) and a unique user (`unique_user` fixture using UUIDs) so tests do not interfere with one another. The `ensure_app_server` fixture also starts the Flask app automatically in a background thread if port 5000 is not already listening."*

### Q4: How does your GitHub Actions CI pipeline work?
> **Answer**:  
> *"`.github/workflows/sqe_pipeline.yml` runs automatically on every push and pull request to `main`. It sets up Python 3.12 and headless Google Chrome, runs all 49 unit tests, boots the Flask Expense Tracker in the background with a `curl` health check, runs all 7 Selenium UI tests, and uploads the generated HTML test reports as build artifacts."*

---

## 4. Beginner-Friendly Command Cheat Sheet

Run these commands inside the `code` folder:

```powershell
# 1. Start the Expense Tracker web app manually (open http://127.0.0.1:5000)
.\.venv\Scripts\python.exe main.py

# 2. Run only Unit Tests (fast, no browser needed)
.\.venv\Scripts\python.exe -m pytest tests/unit_tests -v -m unit

# 3. Run only Selenium UI Tests (auto-starts server if needed)
.\.venv\Scripts\python.exe -m pytest tests/ui -v -m ui

# 4. Run Selenium UI Tests with visible Chrome window
$env:TEST_HEADLESS="false"; .\.venv\Scripts\python.exe -m pytest tests/ui -v -m ui

# 5. Run ALL 56 tests and generate an HTML report
.\.venv\Scripts\python.exe -m pytest -v --html=reports/final_report.html --self-contained-html
```


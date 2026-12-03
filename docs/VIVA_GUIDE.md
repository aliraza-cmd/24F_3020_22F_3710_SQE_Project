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

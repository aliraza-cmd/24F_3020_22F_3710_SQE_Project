# UI & Unit Test Automation Framework — Expense Tracker (SQE Project)

Automated unit and browser UI testing framework built with **pytest**, **Selenium WebDriver**, **Page Object Model (POM)**, and **GitHub Actions CI/CD** for an existing open-source Python Flask Expense Tracker application.

---

## Group Members

| Member | Name | GitHub | Email | Responsibilities |
|---|---|---|---|---|
| **Member 1** | **Ali Asif** | [`@Ali199012`](https://github.com/Ali199012) | `f223710@cfd.nu.edu.pk` | Flask route/WTForms/Settings/Filter unit tests (34 tests), `StatementsHistoryPage` & `SettingsPage` POMs, Statement CRUD/Filter/Logout UI tests, documentation & Viva Guide |
| **Member 2** | **Ali Raza** | [`@aliraza-cmd`](https://github.com/aliraza-cmd) | `devaliraza74@gmail.com` | Application integration & PKR localization, `DriverFactory` & `BasePage` POM architecture, Core Auth/Transaction UI tests, Utility unit tests (15 tests), and CI pipeline |

---

## Project Structure

```text
24F_3020_22F_3710_SQE_Project/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── task_issue.md                 # GitHub Issue template
│   ├── workflows/
│   │   └── sqe_pipeline.yml              # GitHub Actions CI workflow
│   └── pull_request_template.md          # Pull Request review checklist
├── code/
│   ├── app/                              # Flask Expense Tracker web application
│   ├── framework/
│   │   ├── config.py                     # Environment config (URL, browser, headless, timeout)
│   │   └── driver_factory.py             # DriverFactory (Chrome & Firefox support)
│   ├── pages/                            # Page Object Model (POM)
│   │   ├── base_page.py                  # Explicit waits (WebDriverWait) & reusable actions
│   │   ├── auth_page.py                  # Login / Registration page object
│   │   ├── dashboard_page.py             # Dashboard balance & navigation page object
│   │   ├── statement_page.py             # Add / Edit / Delete statement page object
│   │   ├── statements_history_page.py    # Statements history & type filter page object
│   │   └── settings_page.py              # User settings & logout page object
│   ├── tests/
│   │   ├── conftest.py                   # Pytest fixtures (driver, unique_user)
│   │   ├── unit_tests/
│   │   │   ├── test_expense_logic.py     # Utility, Base64, BVA & arithmetic unit tests (15)
│   │   │   ├── test_app_logic.py         # Flask route, WTForms, DB & CSV unit tests (19)
│   │   │   └── test_settings_and_filters.py # Settings, logout & filter unit tests (15)
│   │   └── ui/
│   │       ├── test_expense_ui.py        # Selenium E2E tests: auth, income, expense, validation (4)
│   │       └── test_statements_and_settings_ui.py # E2E tests: filter, edit/delete, settings, logout (3)
│   ├── main.py                           # Flask app entry point
│   ├── pytest.ini                        # Pytest markers & configuration
│   └── requirements.txt                  # Python dependencies
├── docs/
│   ├── SQE_Project_Report.md             # SQE architecture & test execution report (56 tests)
│   ├── GITHUB_COLLABORATION.md           # Issue & PR tracking guide
│   └── VIVA_GUIDE.md                     # 50/50 Viva defense guide for both members
└── README.md                             # Project setup & usage guide
```

---

## Prerequisites & Installation

* Python 3.10+ (tested on Python 3.12)
* Google Chrome or Mozilla Firefox

```bash
cd code
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

---

## Running the Application

```bash
cd code
python main.py
```

The application will run at `http://127.0.0.1:5000`.

---

## Running Tests

### 1. Run Unit Tests
```bash
cd code
pytest tests/unit_tests -v -m unit
```

### 2. Run Selenium UI Tests
The UI test fixture automatically starts the local Flask server in the background if it is not already running (or you can run `python main.py` manually in another terminal):

```bash
cd code
# Headless Chrome (default)
pytest tests/ui -v -m ui

# Visible browser (headed mode)
# Windows PowerShell:
$env:TEST_HEADLESS="false"; pytest tests/ui -v -m ui
```

### 3. Run Full Test Suite & Generate HTML Report
```bash
cd code
pytest -v --html=reports/final_report.html --self-contained-html
```

---

## Continuous Integration (GitHub Actions)

The CI workflow in `.github/workflows/sqe_pipeline.yml` triggers automatically on every `push` and `pull_request` to `main`:
1. Installs Python 3.12, Google Chrome, and project dependencies.
2. Starts the Expense Tracker Flask server in the background.
3. Executes all unit tests (`pytest tests/unit_tests -v -m unit`).
4. Executes all Selenium UI tests in headless mode (`pytest tests/ui -v -m ui`) and uploads the HTML report artifact.

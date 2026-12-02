# UI & Unit Test Automation Framework — Expense Tracker (SQE Project)

Automated unit and browser UI testing framework built with **pytest**, **Selenium WebDriver**, **Page Object Model (POM)**, and **GitHub Actions CI/CD** for an existing open-source Python Flask Expense Tracker application.

---

## Group Members

| Member | Name | GitHub | Email | Responsibilities |
|---|---|---|---|---|
| **Member 1** | **Ali Asif** | [`@Ali199012`](https://github.com/Ali199012) | `f223710@cfd.nu.edu.pk` | Application-level unit & boundary tests (Flask routes, WTForms, SQLAlchemy balance logic), Issue templates, and project documentation |
| **Member 2** | **Ali Raza** | [`@aliraza-cmd`](https://github.com/aliraza-cmd) | `devaliraza74@gmail.com` | Application integration, `DriverFactory` & `BasePage` POM architecture, Selenium E2E UI tests, UI currency localization, and CI pipeline |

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
│   │   └── statement_page.py             # Add Income / Expense statement page object
│   ├── tests/
│   │   ├── conftest.py                   # Pytest fixtures (driver, unique_user)
│   │   ├── unit_tests/
│   │   │   ├── test_expense_logic.py     # Utility, Base64, BVA & arithmetic unit tests
│   │   │   └── test_app_logic.py         # Flask route, WTForms, DB & CSV unit tests
│   │   └── ui/
│   │       └── test_expense_ui.py        # Selenium E2E tests (auth, income, expense, validation)
│   ├── main.py                           # Flask app entry point
│   ├── pytest.ini                        # Pytest markers & configuration
│   └── requirements.txt                  # Python dependencies
├── docs/
│   ├── SQE_Project_Report.md             # SQE architecture & test execution report
│   └── GITHUB_COLLABORATION.md           # Issue & PR tracking guide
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
Start the Flask server in one terminal (`cd code && python main.py`), then in another terminal run:

```bash
cd code
# Headless Chrome (default)
pytest tests/ui -v -m ui

# Visible browser (headed mode)
# Windows PowerShell:
$env:TEST_HEADLESS="false"; pytest tests/ui -v -m ui
```

### 3. Generate HTML Test Report
```bash
cd code
pytest tests/ui -v -m ui --html=reports/ui_test_report.html --self-contained-html
```

---

## Continuous Integration (GitHub Actions)

The CI workflow in `.github/workflows/sqe_pipeline.yml` triggers automatically on every `push` and `pull_request` to `main`:
1. Installs Python 3.12, Google Chrome, and project dependencies.
2. Starts the Expense Tracker Flask server in the background.
3. Executes all unit tests (`pytest tests/unit_tests -v -m unit`).
4. Executes all Selenium UI tests in headless mode (`pytest tests/ui -v -m ui`) and uploads the HTML report artifact.

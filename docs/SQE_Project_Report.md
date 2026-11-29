# Software Quality Engineering (SQE) Project Report
## Automated Test Framework for FinTech Expense Tracker

---

### 1. Executive Summary & Overview
- **Project Title:** UI & Functional Test Automation using Pytest, Selenium WebDriver, and GitHub CI/CD
- **Application Under Test (AUT):** Enterprise-grade FinTech Web Application (Expense Tracker)
- **Tech Stack:** Python 3.12, Flask, SQLAlchemy, Pytest 9.2, Selenium 4.x, Chrome/Firefox Headless Drivers, GitHub Actions.
- **Test Architecture:** Page Object Model (POM) + Factory Design Pattern (`DriverFactory`).
- **Overall Status:** **100% Passed (19/19 Tests Green)**.

---

### 2. Architecture & Design Patterns

```mermaid
flowchart TD
    subgraph Test Layer
        UT["Unit Tests (15 tests)<br>Boundary Value Analysis"]
        UI["Selenium E2E Tests (4 tests)<br>Smoke & Regression"]
    end

    subgraph Framework Layer
        CFG["config.py<br>Environment Config"]
        DF["DriverFactory<br>Chrome / Firefox (Headless/Headed)"]
        BP["BasePage<br>Explicit Waits (Zero time.sleep)"]
    end

    subgraph Page Object Model POM
        AP["AuthPage (/auth)"]
        DP["DashboardPage (/)"]
        SP["StatementPage (/new)"]
    end

    subgraph Application Under Test AUT
        APP["Flask Expense Tracker<br>http://127.0.0.1:5000"]
    end

    UT --> APP
    UI --> AP & DP & SP
    AP & DP & SP --> BP
    BP --> DF
    DF --> CFG
    UI --> APP
```

#### Key Architecture Highlights:
1. **Zero `time.sleep()` Policy:** All DOM interactions wrap Selenium's `WebDriverWait` and `expected_conditions` (EC), ensuring fast and reliable execution.
2. **Factory Design Pattern (`DriverFactory`):** Configurable cross-browser engine supporting both Chrome and Firefox in headed and headless modes.
3. **Boundary Value Analysis (BVA):** High, low, and standard boundary limits tested via `@pytest.mark.parametrize`.
4. **Modernized UI:** Redesigned stylesheet inspired by Stripe/Linear dark mode fintech aesthetics.

---

### 3. Test Cases & Execution Summary

#### A. Unit Tests (`tests/unit_tests/test_expense_logic.py`)
| Test ID | Test Category | Description | Input / Condition | Result |
|---|---|---|---|---|
| TC-UNIT-01 | Positive | Default string token generation | Length = 12 default | **PASS** |
| TC-UNIT-02 | BVA (Min) | Minimum string generation boundary | `limit=1` | **PASS** |
| TC-UNIT-03 | BVA (Normal) | Standard string generation boundary | `limit=16` | **PASS** |
| TC-UNIT-04 | BVA (Max) | High string generation boundary | `limit=64` | **PASS** |
| TC-UNIT-05 | Positive | Unique token generation | Consecutive calls | **PASS** |
| TC-UNIT-06 | Positive | SHA1 hex user ID structure | Valid parameters | **PASS** |
| TC-UNIT-07-09 | Roundtrip | Base64 encode & decode fidelity | Plain strings & special chars | **PASS** |
| TC-UNIT-10 | Negative | Base64 invalid corrupted input | Corrupted Base64 string | **PASS** |
| TC-UNIT-11 | Boundary | Base64 empty string input | `""` | **PASS** |
| TC-UNIT-12 | Arithmetic | Positive income addition | +$1500.00 | **PASS** |
| TC-UNIT-13 | Arithmetic | Expense negation logic | -$350.50 | **PASS** |
| TC-UNIT-14 | Arithmetic | Cumulative net balance calculation | Multi-transaction list | **PASS** |
| TC-UNIT-15 | Boundary | Zero balance boundary check | +$500.00, -$500.00 | **PASS** |

#### B. Selenium End-to-End UI Tests (`tests/ui/test_expense_ui.py`)
| Test ID | Description | Journey / Actions | Verification | Result |
|---|---|---|---|---|
| TC-UI-01 | User Registration & Login | Register new dynamic user, authenticate | Redirect to dashboard, greeting visible, initial balance = 0.0 | **PASS** |
| TC-UI-02 | Add Income Statement | Navigate to `/new`, submit $1000 Salary | Dashboard net balance reflects $1000.00 | **PASS** |
| TC-UI-03 | Add Expense Statement | Add $500 income then $150 expense | Net balance calculated accurately to $350.00 | **PASS** |
| TC-UI-04 | Form Input Validation | Submit empty transaction form | Client/server validation halts submit, remains on `/new` | **PASS** |

---

### 4. Continuous Integration (CI/CD)
- **Workflow File:** `.github/workflows/sqe_pipeline.yml`
- **Runner:** Ubuntu Latest
- **Pipeline Stages:**
  1. Automated environment setup & Python caching.
  2. Headless Google Chrome & WebDriver initialization.
  3. Background application lifecycle boot.
  4. Execution of Unit Test suite with coverage.
  5. Execution of Selenium E2E UI automation suite.
  6. HTML artifact report generation and publishing.

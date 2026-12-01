# Toolshop Automation Team HH

**Software Testing Automation Project – Sprint 1, Sprint 2 & Final Sprint**

![Team CI](https://github.com/HuynhHuy11111/toolshop-automation-team_HH/actions/workflows/ci.yml/badge.svg)

Dự án kiểm thử tự động website Toolshop sử dụng Python, Pytest, Playwright và BDD. Dự án tập trung kiểm thử giao diện người dùng (UI), API, nghiệp vụ mua hàng, kiểm thử hồi quy và phát hiện lỗi trên môi trường BUGGY.

**Repository:** https://github.com/HuynhHuy11111/toolshop-automation-team_HH

---

## 1. Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Pytest | Test execution framework |
| Playwright | Browser automation |
| pytest-bdd | BDD / Gherkin testing |
| pytest-html | HTML test reports |
| pytest-xdist | Parallel testing |
| pytest-rerunfailures | Retry failed tests |
| Docker Compose | Local application environment for CI |
| GitHub Actions | Continuous Integration |
| Git / GitHub | Version control and collaboration |

## 2. Team Members and Responsibilities

| Member | Responsibilities |
|---|---|
| [Member 1 – Full name] | [Sprint 1 tasks and contributions] |
| [Member 2 – Full name] | [Sprint 2 tasks and contributions] |
| Huynh Huy | Sprint 3 – BUGGY regression, CI configuration, bug reporting and documentation |
| [Other member – if applicable] | [Actual assigned tasks] |

*Replace the placeholders with the actual team members and their contributions.*

## 3. Project Structure

```text
toolshop-automation-team_HH/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│
├── docs/
│   ├── BUG_REPORT.md
│   └── images/
│       ├── ci-success.png
│       ├── trace-viewer.png
│       ├── bug-01-search-api.png
│       ├── bug-02-register-password.png
│       ├── bug-03-authentication.png
│       ├── bug-04-cart-line-total.png
│       └── bug-05-add-to-cart-error.png
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── product_page.py
│   └── cart_page.py
│
├── tests/
│   ├── api/
│   │   └── test_api_sprint2.py
│   │
│   ├── bdd/
│   │   ├── features/
│   │   │   └── cart.feature
│   │   └── test_cart_bdd.py
│   │
│   └── ui/
│       ├── test_network.py
│       ├── test_smoke.py
│       └── test_sprint2.py
│
├── toolshop/
│   ├── docker-compose.yml
│   ├── nginx.conf
│   └── start.sh
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

## 4. Testing Scope and Test Cases

### 4.1 API Testing

| Test case | Expected result |
|---|---|
| API status returns 200 | API responds successfully |
| Products returns valid JSON | Response structure is valid |
| Register does not expose password | Sensitive password field is excluded |
| Unauthorized user | API rejects unauthorized access |
| Missing product | API returns appropriate error |
| Authenticated user accesses profile | User profile is accessible |
| Search products – pliers | Matching products are returned |
| Search products – hammer | Matching products are returned |
| Search products – saw | Matching products are returned |
| Search products – wrench | Matching products are returned |

### 4.2 BDD Testing

| Test case | Expected result |
|---|---|
| Add Combination Pliers, quantity 1 | Correct product and quantity in cart |
| Add Claw Hammer, quantity 2 | Correct product and quantity in cart |

### 4.3 UI Testing

| Test case | Expected result |
|---|---|
| Block product images | Product information remains visible |
| Empty product list | No-results state is displayed |
| Search pliers | Matching products are displayed |
| Add Claw Hammer quantity 3 | Correct product and quantity in cart |
| Invalid login | Login validation is displayed |
| Empty contact form | Required-field validation works |
| Search hammer | Only matching products are displayed |
| Product details | Correct product information is displayed |
| Change product quantity | Quantity is updated |
| Display shopping cart | Added product is visible |
| Authenticated account access | User can open My Account |
| Contact form fields | All required fields are available |

**Recorded PROD execution:** 24 test items passed on Chromium in 57.77 seconds.

### 4.4 BUGGY Regression Testing

The project also executes the regression suite against the BUGGY environment to identify known application defects.

The BUGGY regression job is configured with:

- `SPRINT=sprint5-with-bugs`
- `ROUTE_PREFIX=/#`
- `continue-on-error: true`

The BUGGY job is intentionally allowed to report failures without blocking the overall CI workflow.

Detailed defects and reproduction evidence are documented in [BUG_REPORT.md](docs/BUG_REPORT.md).

## 5. Installation and Execution

### 5.1 Requirements

- Python 3.12
- Git
- Internet connection
- Chromium browser installed through Playwright

Docker is not required when executing tests against the hosted PROD and BUGGY environments.

### 5.2 Install dependencies

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

playwright install chromium
```

### 5.3 Run tests on PROD

Configure environment variables:

```powershell
$env:BASE_URL="https://practicesoftwaretesting.com"
$env:API_URL="https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX=""
```

Check API availability:

```powershell
Invoke-RestMethod "$env:API_URL/status"
```

Run the complete test suite:

```powershell
pytest --browser=chromium -v
```

Run tests in parallel:

```powershell
pytest --browser=chromium -n 2 -v
```

### 5.4 Run tests on BUGGY

Configure BUGGY environment:

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
```

Run the complete regression suite:

```powershell
pytest --browser=chromium -v `
  --tracing=retain-on-failure `
  --screenshot=only-on-failure
```

Some tests are expected to fail because BUGGY intentionally contains defects.

View a Playwright trace:

```powershell
$trace = Get-ChildItem .\test-results -Recurse -Filter trace.zip |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1

playwright show-trace $trace.FullName
```

### 5.5 Run BDD tests

```powershell
pytest tests/bdd -v
```

## 6. Continuous Integration – GitHub Actions

The project uses GitHub Actions to automatically execute regression tests.

### 6.1 Workflow triggers

- Push to `main`.
- Pull Request targeting `main`.
- Manual execution using `workflow_dispatch`.

### 6.2 PROD Job

The PROD job executes the complete test suite using a browser matrix:

| Browser | Job |
|---|---|
| Chromium | test (chromium) |
| Firefox | test (firefox) |
| WebKit | test (webkit) |

Configuration:

- Two parallel workers.
- One retry for failed tests.
- Playwright tracing on failure.
- Screenshot capture on failure.
- HTML report generation.

### 6.3 BUGGY Job

A separate BUGGY regression job is configured with:

```yaml
continue-on-error: true

env:
  SPRINT: sprint5-with-bugs
  ROUTE_PREFIX: /#
```

The job:

- Runs the complete test suite on BUGGY.
- Uses Chromium.
- Captures screenshots and traces.
- Generates a separate HTML report.
- Uploads BUGGY test artifacts.

Failures are expected because the BUGGY environment contains intentional defects.

### 6.4 Test Artifacts

The workflow uploads:

- `test-results-chromium`
- `test-results-firefox`
- `test-results-webkit`
- `test-results-buggy`

Each artifact contains available reports, screenshots and Playwright traces.

## 7. CI Execution Evidence

### 7.1 GitHub Actions

The following screenshot demonstrates the successful CI execution across the three PROD browser jobs.

![GitHub Actions CI Success](docs/images/ci-success.png)

### 7.2 Playwright Trace Viewer

Playwright Trace Viewer is used to investigate failed test executions through browser actions, DOM snapshots, screenshots and network activity.

![Playwright Trace Viewer](docs/images/trace-viewer.png)

## 8. BUGGY Defect Report

The project identified defects in the BUGGY environment.

The report includes reproduction steps, expected results, actual results, related tests and screenshot evidence.

| Bug ID | Defect |
|---|---|
| BUG-01 | Product Search API returns unrelated products |
| BUG-02 | Registration API exposes the password field |
| BUG-03 | Authenticated user cannot access the account page |
| BUG-04 | Shopping cart displays an incorrect line total |
| BUG-05 | Add-to-cart displays an error notification despite successful addition |

Full report:

**[View BUG_REPORT.md](docs/BUG_REPORT.md)**

## 9. Use of AI

AI tools were used to assist with test generation, code suggestions, debugging and documentation.

The team reviewed and modified AI-generated code before accepting it into the final project.

### 9.1 AI Development Process

The development process followed two stages:

1. Commit the original AI-generated code without modification.
2. Review the generated code, identify issues, make corrections and commit the revised version separately.

### 9.2 AI Contribution and Review

| AI-generated content | Issues identified | Human modifications |
|---|---|---|
| [Actual AI-generated code/file] | [Actual issue identified] | [Actual correction made] |
| [Actual AI-generated test] | [Actual weakness or incorrect expectation] | [Actual improvement made] |
| [Actual AI-generated documentation] | [Actual missing or inaccurate information] | [Actual correction made] |

### 9.3 Commit Evidence

| Version | Commit ID | Description |
|---|---|---|
| Original AI version | [First commit SHA] | Original AI-generated code, preserved before review |
| Reviewed version | [Second commit SHA] | Corrected and improved code after human review |

AI was used as a supporting tool. The team remained responsible for reviewing, validating and understanding the final implementation.

## 10. Team Workflow

1. Create a feature branch.
2. Implement assigned tests and documentation.
3. Run tests locally on PROD.
4. Run regression tests on BUGGY.
5. Review test results and evidence.
6. Commit and push changes.
7. Create a Pull Request targeting `main`.
8. Wait for CI checks and request code review.
9. Merge only after the required approval and checks are satisfied.

---

**Project:** Toolshop Automation Team HH  
**Repository:** https://github.com/HuynhHuy11111/toolshop-automation-team_HH  
**Testing Framework:** Pytest + Playwright + pytest-bdd  
**CI Platform:** GitHub Actions
### 9.2 AI Contribution and Review

The team used AI to generate an initial implementation for shopping cart total verification.

| AI-generated content | Issues identified | Human modifications |
|---|---|---|
| `docs/ai/ai_generated_cart_total.py` | The original implementation only compared the cart total with the sum of displayed line totals. It did not independently verify whether each product line total was equal to unit price multiplied by quantity. | Added independent line-price verification using `unit_price * quantity`, product and quantity assertions, non-empty checks, and floating-point tolerance. Retained the cart grand-total verification. |

### 9.3 Commit Evidence

| Version | Commit ID | Description |
|---|---|---|
| Original AI version | `08bc457` | Original AI-generated cart total implementation, preserved before review. |
| Reviewed version | `b64aaf5` | Human-reviewed and improved BDD assertions and README documentation. |

AI was used as a supporting development tool. The team reviewed, tested, modified and validated the final implementation before accepting it into the project.
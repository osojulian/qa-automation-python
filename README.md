# QA Automation Framework with Python

![Lint](https://github.com/osojulian/qa-automation-python/actions/workflows/lint.yml/badge.svg)
![API tests](https://github.com/osojulian/qa-automation-python/actions/workflows/api-tests.yml/badge.svg)
![UI tests](https://github.com/osojulian/qa-automation-python/actions/workflows/ui-tests.yml/badge.svg)
![Playwright tests](https://github.com/osojulian/qa-automation-python/actions/workflows/playwright-tests.yml/badge.svg)

A test automation framework built with Python and pytest, covering UI and API testing with CI pipelines on GitHub Actions.

| Suite | Tool | Application under test |
|---|---|---|
| UI tests | Selenium | [SauceDemo](https://www.saucedemo.com/) |
| UI tests | Playwright | [SauceDemo](https://www.saucedemo.com/) |
| API tests | `requests` | [Restful-Booker](https://restful-booker.herokuapp.com/) |

## Highlights

- **Page Object Model** for both UI suites, keeping locators and actions out of the tests.
- **Selenium** tests with a `BasePage` that wraps explicit waits (`WebDriverWait`).
- **Playwright** tests using built-in auto-waiting and web-first assertions (`expect`).
- **API tests** covering the full CRUD flow (create, read, update and delete bookings) with token authentication.
- **pytest fixtures** for setup and teardown, and **parametrized tests** for negative cases.
- **CI pipelines** with GitHub Actions: each suite runs on every push and pull request to `main`.
- **Test reports and traces:** an HTML report on every Playwright run, and Playwright traces when a test fails.
- **Code quality:** linting and formatting with Ruff, enforced in CI.

## Tech Stack

- Python
- pytest
- Selenium
- Playwright (`pytest-playwright`)
- requests
- pytest-html
- Ruff
- GitHub Actions

## Project Structure

```
qa-automation-python/
├── .github/workflows/    # CI pipelines: lint, API, Selenium UI and Playwright UI tests
├── api/                  # API clients: one class per resource (BookingApi)
├── pages/                # Selenium Page Objects: locators and actions for each page
│   └── playwright/       # Playwright Page Objects
├── tests/                # Selenium UI test cases
│   ├── api/              # API test cases
│   │   └── conftest.py   # API fixtures (payload, credentials, token)
│   └── playwright/       # Playwright UI test cases
├── conftest.py           # Shared Selenium fixtures (WebDriver setup and teardown)
├── pyproject.toml        # Ruff configuration (linting and formatting rules)
├── pytest.ini            # pytest configuration (base URL for Playwright tests)
├── requirements.txt      # Project dependencies
└── README.md
```

## Getting Started

**Prerequisites:** Python 3 and Git. Google Chrome is required to run the Selenium tests locally.

1. Clone the repository:

   ```bash
   git clone https://github.com/osojulian/qa-automation-python.git
   cd qa-automation-python
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv

   # Windows (Git Bash)
   source .venv/Scripts/activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies and the Playwright browser:

   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. Create a `.env` file from the template and fill in the credentials:

   ```bash
   cp .env.example .env
   ```

   The test credentials are public demo accounts: SauceDemo (`standard_user` / `secret_sauce`) and Restful-Booker (`admin` / `password123`).

## Running the Tests

```bash
# All tests
pytest -v

# API tests only
pytest tests/api -v

# Selenium UI tests only
pytest tests --ignore=tests/api --ignore=tests/playwright -v

# Playwright UI tests only (add --headed to see the browser)
pytest tests/playwright -v
```

The base URL for the Playwright tests is set in `pytest.ini`. To run them against another environment, override it from the command line:

```bash
pytest tests/playwright --base-url https://your-environment.example.com
```

## Code Quality

The project uses [Ruff](https://docs.astral.sh/ruff/) for linting and formatting. The rules are defined in `pyproject.toml`.

```bash
# Check the code for errors and import order
ruff check .

# Check the formatting without changing any file
ruff format --check .

# Apply the formatting
ruff format .
```

## Test Reports

To generate an HTML report locally:

```bash
pytest tests/playwright --html=reports/report.html --self-contained-html
```

Then open `reports/report.html` in your browser.

## Continuous Integration

Each suite, plus the lint checks, has its own GitHub Actions workflow, triggered on every push and pull request to `main`:

| Workflow | What it runs |
|---|---|
| `lint.yml` | Ruff linting and formatting checks |
| `api-tests.yml` | API tests |
| `ui-tests.yml` | Selenium UI tests in headless Chrome |
| `playwright-tests.yml` | Playwright UI tests, with an HTML report and traces |

The credentials are stored as **GitHub Secrets** and passed to each workflow as environment variables. Each workflow only receives the secrets it needs.

The Playwright workflow uploads two artifacts:

- **`playwright-html-report`:** the HTML report, uploaded on every run. Open the workflow run in the **Actions** tab and download it from the **Artifacts** section of the Summary.
- **`playwright-trace`:** traces for failed tests only (`--tracing=retain-on-failure`). To inspect a failure step by step, unzip the artifact and run:

  ```bash
  playwright show-trace path/to/trace.zip
  ```

## Roadmap

**Selenium UI tests**
- [x] Project setup with pytest fixtures
- [x] Smoke test for the login page
- [x] Page Object Model: login, inventory, cart and checkout pages
- [x] Login tests (positive and negative)
- [x] Cart tests: add and remove products, cart contents
- [x] Checkout tests: full flow and missing-information cases
- [x] `BasePage` with explicit waits (`WebDriverWait`)

**API tests**
- [x] CRUD tests against Restful-Booker with token authentication and fixtures

**Playwright UI tests**
- [x] Login tests (positive and parametrized negative cases)
- [x] Inventory, cart and checkout tests (full flow and missing-information cases)

**CI and tooling**
- [x] GitHub Actions pipelines for API, Selenium and Playwright tests
- [x] HTML test reports
- [x] Playwright traces for failed tests
- [x] Linting and formatting with Ruff

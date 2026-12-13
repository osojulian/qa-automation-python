# QA Automation Framework with Python

![API tests](https://github.com/osojulian/qa-automation-python/actions/workflows/api-tests.yml/badge.svg)
![UI tests](https://github.com/osojulian/qa-automation-python/actions/workflows/ui-tests.yml/badge.svg)
![Playwright tests](https://github.com/osojulian/qa-automation-python/actions/workflows/playwright-tests.yml/badge.svg)


Automated tests built with Python and pytest:

- **UI tests** for [SauceDemo](https://www.saucedemo.com/) with Selenium, following the Page Object Model (POM).
- **UI tests** for [SauceDemo](https://www.saucedemo.com/) with Playwright, using its built-in auto-waiting and web-first assertions (`expect`).
- **API tests** for [Restful-Booker](https://restful-booker.herokuapp.com/) with `requests`, covering the full CRUD flow (create, read, update and delete bookings) with token authentication.

## Tech Stack

- Python
- pytest
- Selenium
- Playwright (`pytest-playwright`)
- requests

## Project Structure

```
qa-automation-python/
├── api/                  # API clients: one class per resource (BookingApi)
├── pages/                # Selenium Page Objects: locators and actions for each page
│   └── playwright/       # Playwright Page Objects
├── tests/                # Selenium UI test cases
│   ├── api/              # API test cases
│   │   └── conftest.py   # API fixtures (payload, credentials, token)
│   └── playwright/       # Playwright UI test cases
├── conftest.py           # Shared Selenium fixtures (WebDriver setup and teardown)
├── pytest.ini            # pytest configuration (base URL for Playwright tests)
├── requirements.txt      # Project dependencies
└── README.md
```

## How to Run

**Prerequisites:** Python 3.x. Google Chrome is required for the Selenium tests.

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

3. Install dependencies and the Playwright browser:

   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. Run the tests:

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

## Roadmap

- [x] Project setup with pytest fixtures
- [x] Smoke test for the login page
- [x] Page Object Model: login, inventory and cart pages
- [x] UI tests: login (positive and negative), add and remove from cart
- [x] UI tests: cart shows added products
- [x] Page Object Model: checkout pages
- [x] UI tests: full checkout flow (products and order confirmation)
- [x] BasePage with explicit waits (`WebDriverWait`)
- [x] UI tests: checkout negative cases (missing information)
- [x] API tests with `requests` against [Restful-Booker](https://restful-booker.herokuapp.com/): CRUD with token auth and fixtures
- [x] CI pipeline with GitHub Actions
- [x] Playwright UI tests: login (positive and parametrized negative cases)
- [x] Playwright UI tests: inventory, cart and checkout (full flow and missing-information cases)
- [x] CI pipeline for Playwright tests
- [ ] HTML test reports
- [ ] Linting with Ruff

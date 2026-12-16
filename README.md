# 🧪 Sauce Demo Test Automation

Automated UI tests for the [Sauce Demo](https://www.saucedemo.com) shopping
website, built with **Python, Selenium and pytest** using the **Page Object
Model (POM)**.

## ✅ What is tested

| Area     | Tests                                                                |
| -------- | -------------------------------------------------------------------- |
| Login    | Valid login, locked user, wrong user, empty username, empty password |
| Products | Page title, number of products, add to cart, remove from cart        |
| Cart     | Cart title, added items are shown, remove item in cart               |
| Checkout | Full order end-to-end, required field errors                         |

**Total: 16 tests**

## 🧠 Test strategy and design decisions

- **Smoke vs regression:** `smoke` tests cover the critical path a customer
  needs: valid login, products page, add to cart, cart page and a full order.
  `regression` tests cover negative cases and details, such as login errors,
  empty checkout fields and removing items.
- **Test isolation:** every test opens a fresh Chrome browser through the
  `driver` fixture, and the browser is closed after the test, even if it fails.
  Tests do not depend on each other.
- **Assertions only in tests:** page classes in `pages/` hold locators and
  actions only. All `assert` statements are in `tests/`.
- **Stable waits:** an implicit wait is set for all tests, and the Cart and
  Checkout page objects first wait for an element that only exists on that page.
  This fixed flaky tests that read the previous page too early.
- **Test data:** login details are in a fixture in `conftest.py`. Other data is
  kept in `@pytest.mark.parametrize` tables, so a new case is one new line. Only
  fake names (for example "Test User") are used.

## 🛠️ Tech stack

- Python
- Selenium WebDriver
- pytest (fixtures, parametrize, markers, hooks)
- pytest-html (HTML reports)
- Page Object Model

## 📁 Project structure

```
sithi-automation/
├── pages/            # Page classes (locators + actions)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/            # Test files (all assertions are here)
├── screenshots/      # Screenshots (saved automatically on failure)
├── practice/         # My earlier learning exercises (not part of the test suite)
├── conftest.py       # Shared fixtures + screenshot on failure
├── pytest.ini        # pytest settings and markers
└── requirements.txt  # Packages to install
```

## ▶️ How to run

**Prerequisites:** Python 3.10 or newer and Google Chrome. Selenium downloads
the matching Chrome driver automatically.

```bash
# 1. Create a virtual environment
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# 3. Install packages
pip install -r requirements.txt

# 4. Run all tests
pytest

# Run one test file
pytest tests/test_login_pom.py

# Run only smoke tests
pytest -m smoke

# Create an HTML report
pytest --html=report.html --self-contained-html
```

## ✨ Features

- **Page Object Model:** each page has its own class, so a locator change is
  fixed in one place
- **Shared fixtures** in `conftest.py` for browser setup and login
- **Data-driven tests** with `@pytest.mark.parametrize`
- **Markers:** `smoke` and `regression` test groups
- **Screenshot on failure:** a pytest hook saves a screenshot automatically when
  a test fails
- **HTML report** with pytest-html

## 📊 HTML test report

![HTML report](screenshots/html_report.png)

## 📸 Order complete

![Order complete](screenshots/order_complete.png)

## 🗺️ Future plans

- Run the tests automatically on every push with GitHub Actions (CI)
- Headless browser mode
- API tests
- More coverage: product sorting and other Sauce Demo users

## 👩‍💻 Author

**Sabikun Nahar Sithi** · GitHub: [@sithijinia](https://github.com/sithijinia)

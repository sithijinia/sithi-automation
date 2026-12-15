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

## 🛠️ Tech stack

- Python
- Selenium WebDriver
- pytest (fixtures, parametrize, markers)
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
├── tests/            # Test files
├── screenshots/      # Screenshots (saved automatically on failure)
├── practice/         # Earlier learning exercises
├── conftest.py       # Shared fixtures + screenshot on failure
├── pytest.ini        # pytest settings and markers
└── requirements.txt  # Packages to install
```

## ▶️ How to run

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install packages
pip install -r requirements.txt

# 3. Run all tests
pytest

# Run only smoke tests
pytest -m smoke

# Create an HTML report
pytest --html=report.html --self-contained-html
```

## ✨ Features

- **Page Object Model**: each page has its own class, so a locator change is
  fixed in one place
- **Fixtures** in `conftest.py`: browser setup and login are shared by all tests
- **Data-driven tests** with `@pytest.mark.parametrize`
- **Markers**: `smoke` and `regression` test groups
- **Screenshot on failure**: a screenshot is saved automatically when a test
  fails
- **Stable waits**: each page object waits for an element unique to that page

## 📸 Order complete

![Order complete](screenshots/order_complete.png)

## 👩‍💻 Author

**Sabikun Nahar Sithi** GitHub: [@sithijinia](https://github.com/sithijinia)

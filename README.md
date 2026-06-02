## 📁 Project Structure

```
Playwright-Python/
├── pages/          # Page Object classes (one per page/component)
├── tests/          # pytest test files
├── utils/          # Helper utilities and reusable functions
├── Git/            # Git workflow notes / references
├── conftest.py     # Core pytest fixtures (browser/page setup)
├── fixtures.py     # Extended fixtures (e.g. pre-logged-in state)
├── reports         # Test reports output
└── screens         # Screenshots captured during test runs
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Playwright](https://playwright.dev/python/) | Browser automation |
| [pytest](https://docs.pytest.org/) | Test framework & runner |
| Python 3.9+ | Language |
| Page Object Model | Test architecture pattern |

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/dhanyashri1704-crypto/Playwright-Python.git
cd Playwright-Python
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install playwright pytest pytest-playwright
playwright install chromium
```

---

## 🚀 Running Tests

### Run all tests

```bash
pytest tests/
```

### Run with verbose output

```bash
pytest tests/ -v
```

### Run in headed mode (see the browser)

```bash
pytest tests/ --headed
```

### Run a specific test file

```bash
pytest tests/test_login.py -v
```

### Generate an HTML report

```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

---

## 🔑 Test Credentials

The app under test is [SauceDemo](https://www.saucedemo.com/). The following credentials are used:

| Username | Password | Access |
|---|---|---|
| `standard_user` | `secret_sauce` | Full access |
| `locked_out_user` | `secret_sauce` | Login blocked |
| `problem_user` | `secret_sauce` | Broken UI |
| `performance_glitch_user` | `secret_sauce` | Slow response |

> ⚠️ These are public demo credentials provided by SauceDemo for testing purposes.

---

## 🧩 Key Concepts

### `conftest.py` — Base Page Fixture

Sets up a fresh Chromium browser and navigates to `saucedemo.com` before each test:

```python
@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")
        yield page
        page.close()
```

### `fixtures.py` — Pre-authenticated Fixture

Extends the base fixture with a fully logged-in state, so tests that need to start post-login don't repeat login steps:

```python
@pytest.fixture
def logged_in_page(page):
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    return page
```

### Page Object Model

Each page of the application is represented as a Python class in `pages/`, encapsulating selectors and actions. Tests import page objects and call their methods — keeping tests clean and maintainable.

---

## 📊 Test Coverage Areas

- ✅ Login / Logout
- ✅ Product listing page
- ✅ Add / Remove items from cart
- ✅ Checkout flow
- ✅ Sorting and filtering products

---

## 📸 Screenshots

Screenshots captured during test runs are saved to the `screens/` directory for debugging failures.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add: your feature description"`
4. Push and open a Pull Request

---

## 📄 License

This project is for educational/practice purposes. SauceDemo is a demo application provided by Sauce Labs.

---

*Built with ❤️ using Playwright + pytest*

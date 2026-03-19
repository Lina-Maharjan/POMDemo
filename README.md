# POMDemo - Selenium Page Object Model Testing Framework

A comprehensive Selenium automation testing framework implementing the **Page Object Model (POM)** design pattern for testing the [Sauce Demo](https://www.saucedemo.com) e-commerce application.

## 📋 Overview

This project demonstrates best practices in Selenium automation testing by implementing the Page Object Model pattern. It automates the complete user journey on Sauce Demo, including login, product selection, cart management, checkout, and order completion.

## 🎯 Test Scenario

The framework automates the following end-to-end workflow:

1. **Login** - Authenticate with test credentials
2. **Browse Products** - Navigate to home page and view products
3. **Add to Cart** - Select and add items to shopping cart
4. **Checkout** - Initiate the checkout process
5. **Enter Information** - Fill in customer details (name, postal code)
6. **Complete Order** - Finish the purchase and view order confirmation

## 🏗️ Project Structure

```
POMDemo/
├── Pages/                    # Page Object Models
│   ├── login_page.py        # Login page interactions
│   ├── homePage.py          # Home/Products page interactions
│   ├── yourCart.py          # Shopping cart page interactions
│   ├── your_information.py  # Customer information form
│   ├── finish_button.py     # Order confirmation page
│   ├── backHome.py          # Back home navigation
│   ├── hamburger_logout.py  # Logout functionality
│   └── __init__.py
├── Test/                     # Test Cases
│   ├── logintest.py         # End-to-end test execution
│   └── __init__.py
├── __init__.py
└── README.md
```

## 🔧 Prerequisites

- **Python** 3.7 or higher
- **Selenium** 4.x
- **ChromeDriver** (compatible with your Chrome browser version)
- **Chrome Browser**

## 📦 Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd Selenium_Python
```

### 2. Install dependencies

```bash
pip install selenium
```

### 3. Download ChromeDriver

- Download ChromeDriver from [chromedriver.chromium.org](https://chromedriver.chromium.org/)
- Ensure the version matches your Chrome browser
- Add ChromeDriver to your system PATH or place it in the project directory

## 🚀 Running Tests

### Run the complete test suite

```bash
python -m POMDemo.Test.logintest
```

### Run from project root

```bash
cd /path/to/Selenium_Python
python -m POMDemo.Test.logintest
```

## 📖 Page Object Models

### LoginPage (`Pages/login_page.py`)

Handles user authentication

- `enter_username(username)` - Enter username in textbox
- `enter_password(password)` - Enter password in textbox
- `click_login()` - Click login button
- `login(username, password)` - Complete login flow

### HomePage (`Pages/homePage.py`)

Manages product listing and cart navigation

- `click_products()` - Navigate to products
- `click_cart()` - Navigate to shopping cart

### YourCart (`Pages/yourCart.py`)

Handles shopping cart operations

- `click_checkout()` - Proceed to checkout

### Information (`Pages/your_information.py`)

Manages customer information entry

- `click_find_title()` - Focus on title field
- `enter_firstName(name)` - Enter customer first name
- `enter_lastName(name)` - Enter customer last name
- `enter_zip(zip_code)` - Enter postal code
- `click_button()` - Submit information form

### FinishButton (`Pages/finish_button.py`)

Handles order confirmation

- `click_title_button()` - Click finish order button

## ✨ Key Features

- ✅ **Page Object Model Pattern** - Clean separation of page locators and actions
- ✅ **Reusable Components** - Modular page classes for easy maintenance
- ✅ **End-to-End Testing** - Complete user workflow automation
- ✅ **Implicit Waits** - Handles page load delays
- ✅ **Cross-browser Ready** - Easy to extend for other browsers

## 🔐 Test Credentials

Use these credentials from Sauce Demo for testing:

- **Username**: `standard_user`
- **Password**: `secret_sauce`

## 📝 Best Practices Implemented

1. **Separation of Concerns** - Page objects separate locators from test logic
2. **DRY Principle** - Reusable page methods eliminate code duplication
3. **Maintainability** - Changes to page structure only affect page object classes
4. **Scalability** - Easy to add new page objects and test cases

## ⚙️ Customization

### Modify Test Credentials

Edit `Test/logintest.py` and update:

```python
login.enter_username("your_username")
login.enter_password("your_password")
```

### Add Explicit Waits

Replace `time.sleep()` with WebDriverWait for better performance:

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 10)
element = wait.until(EC.presence_of_element_located(locator))
```

### Extend with More Tests

Create new test files in the `Test/` folder and import page objects as needed.

## 🛠️ Troubleshooting

| Issue                  | Solution                                                        |
| ---------------------- | --------------------------------------------------------------- |
| ChromeDriver not found | Ensure ChromeDriver is in PATH or same directory                |
| Element not found      | Verify selectors in page objects match current website          |
| Module import errors   | Ensure `__init__.py` files exist in all directories             |
| Tests failing          | Check if Sauce Demo UI has changed; update locators accordingly |

## 📚 Additional Resources

- [Selenium Python Documentation](https://selenium-python.readthedocs.io/)
- [Page Object Model Best Practices](https://www.saucedemo.com/)
- [WebDriverWait Documentation](https://selenium-python.readthedocs.io/waits.html)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to fork this repository and submit pull requests.

---

**Note**: This framework uses implicit waits. For production automation, consider implementing explicit waits with WebDriverWait for better reliability.

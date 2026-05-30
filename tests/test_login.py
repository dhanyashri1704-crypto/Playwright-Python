from pages.login_page import LoginPage
from playwright.sync_api import Page, expect

def test_successful_login(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("standard_user", "secret_sauce")
    # URL check
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    # Tiitle check
    assert page.title() == "Swag Labs"
    # Menu button check
    menu_button = page.get_by_role("button", name="Open Menu")
    expect(menu_button).to_be_visible()
    # Shopping cart check
    shopping_cart = page.locator(".shopping_cart_link")
    expect(shopping_cart).to_be_visible()

def test_failed_login(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("incorrectUser", "Password123 ")
    # Error message check
    expect(loginpage.error_message).to_have_text("Epic sadface: Username and password do not match any user in this service")

def test_invalid_password(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("standard_user", "incorrectPassword")
    #password error message check
    expect(loginpage.error_message).to_contain_text("Epic sadface: Username and password do not match any user in this service")

def test_empty_fields(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("","")
    # Empty fields error message check
    expect(loginpage.error_message).to_have_text("Epic sadface: Username is required")

def test_locked_out_user(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("locked_out_user", "secret_sauce")
    # Locked out user error message check       
    expect(loginpage.error_message).to_have_text("Epic sadface: Sorry, this user has been locked out.")

def test_without_username(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("", "secret_sauce")
    # Error message check
    expect(loginpage.error_message).to_have_text("Epic sadface: Username is required")

def test_without_password(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("standard_user", "")
    # Error message check
    expect(loginpage.error_message).to_have_text("Epic sadface: Password is required")    

def test_case_sensitive_username(page: Page):
    loginpage = LoginPage(page)
    loginpage.login("Standard_User", "secret_sauce")
    # Error message check
    expect(loginpage.error_message).to_have_text("Epic sadface: Username and password do not match any user in this service") 

def test_inputfield_is_empty_while_launching(page: Page):
    # Check if username and password fields are empty on page load
    username_input = page.locator("#user-name")
    password_input = page.locator("#password")
    expect(username_input).to_be_empty()
    expect(password_input).to_be_empty()    
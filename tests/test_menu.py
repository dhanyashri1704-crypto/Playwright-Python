from pages.menu_page import MenuPage
from pages.home_page import HomePage
from playwright.sync_api import Page, expect
from fixtures import logged_in_page

def test_menu_all_items(logged_in_page: Page):
    menu_page = MenuPage(logged_in_page)
    home_page = HomePage(logged_in_page)
    home_page.menu_button.click()
    menu_page.click_all_items()
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(menu_page.menu_all_items).to_be_visible()
    expect(menu_page.menu_about).to_be_visible()
    expect(menu_page.menu_logout).to_be_visible()
    expect(menu_page.menu_reset_app_state).to_be_visible()

def test_menu_about(logged_in_page: Page):
    menu_page = MenuPage(logged_in_page)
    home_page = HomePage(logged_in_page)
    home_page.menu_button.click()
    menu_page.click_about()
    expect(logged_in_page).to_have_url("https://saucelabs.com/")

def test_menu_logout(logged_in_page: Page):
    menu_page = MenuPage(logged_in_page)
    home_page = HomePage(logged_in_page)
    home_page.menu_button.click()
    menu_page.click_logout()
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/")
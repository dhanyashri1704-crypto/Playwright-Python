from fixtures import logged_in_page
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_home_page_url_title(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # check URL and title after login
    expect(logged_in_page).to_have_url(home_page.url)
    assert logged_in_page.title() == "Swag Labs"
    # check products title is visible and has correct text
    expect(home_page.products_title).to_have_text("Products")

def test_product_items(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # check that all 6 products are visible and have correct count
    for i in range(6):
        expect(home_page.product_items.nth(i)).to_be_visible()
    expect(home_page.product_items).to_have_count(6)

def test_filter_products(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # filter products functionality check
    home_page.filter_products("lohi")  # value attribute, not visible text
    expect(home_page.product_prices).to_have_text([
        "$7.99", "$9.99", "$15.99", "$15.99", "$29.99", "$49.99"
    ])

def test_add_to_cart(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # Check add to cart functionality
    home_page.add_product_to_cart("Sauce Labs Backpack")
    expect(home_page.shopping_cart).to_have_text("1")

def test_menu_button(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # Check menu button functionality
    expect(home_page.menu_button).to_be_visible()
    home_page.menu_button.click()
    expect(home_page.page.locator(".bm-menu")).to_be_visible()

def test_footer(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    # Check footer icons and text
    for icon in home_page.footer:
        expect(icon).to_be_visible()
    expect(home_page.footer_text).to_have_text("© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy") 

#def test_footer_links(logged_in_page: Page):
    #home_page = HomePage(logged_in_page)
    # Check footer links functionality
    #home_page.footer_icon_click("twitter")
    #expect(home_page.page).to_have_url("https://twitter.com/saucelabs")
    #home_page.footer_icon_click("facebook")
    #expect(home_page.page).to_have_url("https://www.facebook.com/saucelabs")
    #home_page.footer_icon_click("linkedin")
    #expect(home_page.page).to_have_url("https://www.linkedin.com/company/sauce-labs/")
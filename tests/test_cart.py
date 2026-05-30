from fixtures import logged_in_page
from pages.cart_page import CartPage
from pages.home_page import HomePage
from playwright.sync_api import Page, expect


def test_cart_page(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Verify that the item is added to the cart
    expect(cart_page.cart_item_name).to_have_text("Sauce Labs Onesie")
    expect(cart_page.cart_item_price).to_have_text("$7.99")
    expect(cart_page.cart_item_description).to_have_text("Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel.")

    # Remove the item from the cart
    cart_page.click_remove_button()

    # Verify that the item is removed from the cart
    expect(cart_page.cart_item_count).to_be_hidden()

def test_checkout_button(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()
    expect(cart_page.cart_title).to_have_text("Your Cart")
    # Click on the checkout button
    cart_page.click_checkout_button()
    expect(cart_page.cart_your_information_title).to_have_text("Checkout: Your Information")
    # Verify that the user is navigated to the checkout page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")    

def test_continue_shopping_button(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the continue shopping button
    cart_page.click_continue_shopping_button()

    # Verify that the user is navigated back to the home page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_checkout_process(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the checkout button
    cart_page.click_checkout_button()

    # Enter checkout information
    cart_page.enter_checkout_information("John", "Doe", "12345")
    cart_page.click_continue_button()
    expect(cart_page.cart_checkout_overview_title).to_have_text("Checkout: Overview")
    expect(cart_page.cart_payment_information.nth(0)).to_have_text("Payment Information:")
    expect(cart_page.cart_payment_value).to_have_text("SauceCard #31337")
    expect(cart_page.cart_shipping_information.nth(1)).to_have_text("Shipping Information:")
    expect(cart_page.cart_shipping_value).to_have_text("FREE PONY EXPRESS DELIVERY!")
    expect(cart_page.cart_total_price).to_have_text("Total: $8.63")
    cart_page.click_finish_button()
    # Verify that the user is navigated to the order confirmation page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(cart_page.cart_checkout_success_title).to_have_text("Checkout: Complete!")
    expect(cart_page.cart_order_confirmation_message).to_have_text("Thank you for your order!")
    # Click on the back home button
    cart_page.click_back_home_button()
    # Verify that the user is navigated back to the home page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_checkout_your_information_error_message(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the checkout button
    cart_page.click_checkout_button()

    # Click on the continue button without entering any information
    cart_page.click_continue_button()

    # Verify that the error message is displayed
    expect(cart_page.cart_your_information_title).to_have_text("Checkout: Your Information")
    expect(cart_page.page.locator(".error-message-container")).to_have_text("Error: First Name is required")

def test_cancel_button(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the checkout button
    cart_page.click_checkout_button()

    # Click on the cancel button
    cart_page.click_cancel_button()

    # Verify that the user is navigated back to the cart page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/cart.html")

def test_remove_item_from_cart(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the remove button
    cart_page.click_remove_button()

    # Verify that the item is removed from the cart
    expect(cart_page.cart_item_count).to_be_hidden()

def test_cart_item_count(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    for i in ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt", "Sauce Labs Fleece Jacket", "Sauce Labs Onesie", "Test.allTheThings() T-Shirt (Red)"]:
        home_page.add_product_to_cart(i)

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Verify that the cart item count is displayed and has the correct value
    expect(cart_page.cart_item_count).to_be_visible()
    expect(cart_page.cart_item_count).to_have_text("6")

def test_cart_item_details(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Verify that the item details are displayed correctly
    expect(cart_page.cart_item_name).to_have_text("Sauce Labs Onesie")
    expect(cart_page.cart_item_price).to_have_text("$7.99")
    expect(cart_page.cart_item_description).to_have_text("Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel.")

def test_continue_shopping_button_from_checkout(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the continue shopping button
    cart_page.click_continue_shopping_button()

    # Verify that the user is navigated back to the home page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_cancel_button_from_checkout(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    # Add an item to the cart
    home_page.add_product_to_cart("Sauce Labs Onesie")

    # Click on the cart item to go to the cart page
    cart_page.click_cart_item()

    # Click on the checkout button
    cart_page.click_checkout_button()

    # Click on the cancel button
    cart_page.click_cancel_button()

    # Verify that the user is navigated back to the cart page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/cart.html")     
from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_item = page.locator(".shopping_cart_link")
        self.cart_title = page.locator(".title")
        self.cart_remove_button = page.locator("#remove-sauce-labs-onesie")
        self.cart_item_count = page.locator(".shopping_cart_badge")
        self.cart_item_name = page.locator(".inventory_item_name")
        self.cart_item_price = page.locator(".inventory_item_price")
        self.cart_item_description = page.locator(".inventory_item_desc")
        self.cart_continue_shopping_button = page.locator("#continue-shopping")
        self.cart_checkout_button = page.locator("#checkout")
        self.cart_your_information_title = page.locator(".title")
        self.cart_first_name = page.locator("#first-name")
        self.cart_last_name = page.locator("#last-name")
        self.cart_zip_code = page.locator("#postal-code")
        self.cart_cancel_button = page.locator("#cancel")
        self.cart_continue = page.locator("#continue")
        self.cart_checkout_overview_title = page.locator(".title")
        self.cart_payment_information = page.locator(".summary_info_label")
        self.cart_payment_value = page.locator(".summary_value_label").nth(0)
        self.cart_shipping_information = page.locator(".summary_info_label")
        self.cart_shipping_value = page.locator(".summary_value_label").nth(1)
        self.cart_back_home_button = page.locator(".summary_value_label").nth(2)
        self.cart_total_price = page.locator(".summary_total_label")
        self.cart_finish_button = page.locator("#finish")
        self.cart_checkout_success_title = page.locator(".title")
        self.cart_order_confirmation_message = page.locator(".complete-header")
        self.cart_back_home_button = page.locator("#back-to-products")

    def click_continue_shopping_button(self):
        self.cart_continue_shopping_button.click()

    def click_cart_item(self):
        self.cart_item.click()
    
    def click_remove_button(self):
        self.cart_remove_button.click()

    def click_checkout_button(self):
        self.cart_checkout_button.click()

    def get_cart_item_count(self):
        return self.cart_item_count.text_content() 

    def  enter_checkout_information(self, first_name: str, last_name: str, zip_code: str):
        self.cart_first_name.fill(first_name)
        self.cart_last_name.fill(last_name)
        self.cart_zip_code.fill(zip_code)

    def click_continue_button(self):
        self.cart_continue.click()
    
    def click_cancel_button(self):
        self.cart_cancel_button.click()
    
    def click_finish_button(self):
        self.cart_finish_button.click()
    
    def click_back_home_button(self):
        self.cart_back_home_button.click()
    


    
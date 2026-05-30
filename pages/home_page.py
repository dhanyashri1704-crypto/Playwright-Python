from playwright.sync_api import Page
class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.url="https://www.saucedemo.com/inventory.html"
        self.products_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_descriptions = page.locator(".inventory_item_desc")
        self.product_prices = page.locator(".inventory_item_price")
        self.filter_dropdown = page.locator(".product_sort_container")
        self.shopping_cart = page.locator(".shopping_cart_link")
        self.add_to_cart_buttons = page.locator(".btn.btn_primary.btn_small.btn_inventory")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.footer = [page.locator(".social_twitter"), page.locator(".social_facebook"), page.locator(".social_linkedin")]
        self.footer_text = page.locator(".footer_copy")

    def filter_products(self, filter_option: str):
        self.filter_dropdown.select_option(filter_option)
    
    def add_product_to_cart(self, product_name: str):
        product_locator = self.page.locator(f".inventory_item:has-text('{product_name}')")
        add_to_cart_button = product_locator.locator(".btn.btn_primary.btn_small.btn_inventory")
        add_to_cart_button.click()

    def footer_icon_click(self, icon_name: str):
        icon_locator = self.page.locator(f".social_{icon_name}")
        icon_locator.click()
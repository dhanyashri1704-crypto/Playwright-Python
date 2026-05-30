from playwright.sync_api import Page

class MenuPage:
    def __init__(self, page: Page):
        self.page = page
        self.menu_all_items = page.locator("#inventory_sidebar_link")
        self.menu_about = page.locator("#about_sidebar_link")
        self.menu_logout = page.locator("#logout_sidebar_link")
        self.menu_reset_app_state = page.locator("#reset_sidebar_link")
        self.menu_close = page.locator("#react-burger-cross-btn")

    def click_all_items(self):
        self.menu_all_items.click()

    def click_about(self):
        self.menu_about.click()
    
    def click_logout(self):
        self.menu_logout.click()
    
    def click_reset_app(self):
        self.menu_reset_app_state.click()
    
    def click_close(self):
        self.menu_close.click()
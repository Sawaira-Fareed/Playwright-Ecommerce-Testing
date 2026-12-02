class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.page_title = page.locator('[data-test="title"]')
        self.backpack_add_btn = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.menu_btn = page.locator('#react-burger-menu-btn')
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')

    def add_backpack_to_cart(self):
        self.backpack_add_btn.click()

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_btn.click()
        self.logout_link.click()

class CartPage:
    def __init__(self, page):
        self.page = page
        self.remove_backpack_btn = page.locator('[data-test="remove-sauce-labs-backpack"]')
        self.checkout_btn = page.locator('[data-test="checkout"]')
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_btn = page.locator('[data-test="continue"]')
        self.finish_btn = page.locator('[data-test="finish"]')
        self.complete_header = page.locator('[data-test="complete-header"]')
        self.cart_item = page.locator('[data-test="inventory-item"]')

    def remove_backpack(self):
        self.remove_backpack_btn.click()

    def complete_checkout(self, first_name: str, last_name: str, postal_code: str):
        self.checkout_btn.click()
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_btn.click()
        self.finish_btn.click()

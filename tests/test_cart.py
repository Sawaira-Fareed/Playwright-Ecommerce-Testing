from playwright.sync_api import expect

def test_add_product_to_cart(login_page, inventory_page):
    # TC-03: Login and add one product to the cart (intentionally failing first for trace capture)
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()
    expect(inventory_page.cart_badge).to_have_text("1")

def test_remove_product_from_cart(login_page, inventory_page, cart_page):
    # TC-04 (Bonus): Remove a product from the cart
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()
    cart_page.remove_backpack()
    expect(cart_page.cart_item).to_have_count(0)

def test_complete_checkout(login_page, inventory_page, cart_page):
    # TC-05 (Bonus): Complete checkout with dummy details
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()
    cart_page.complete_checkout("John", "Doe", "12345")
    expect(cart_page.complete_header).to_have_text("Thank you for your order!")

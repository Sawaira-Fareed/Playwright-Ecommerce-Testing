import re
from playwright.sync_api import expect

def test_valid_login(login_page, inventory_page, page):
    # TC-01: Login with valid credentials
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r".*inventory\.html"))
    expect(inventory_page.page_title).to_have_text("Products")

def test_invalid_password_login(login_page):
    # TC-02: Login with an invalid password
    login_page.login("standard_user", "wrong_password")
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )

def test_logout(login_page, inventory_page):
    # TC-06 (Bonus): Log out from the website
    login_page.login("standard_user", "secret_sauce")
    inventory_page.logout()
    expect(login_page.login_button).to_be_visible()

def test_locked_out_login(login_page):
    # Extra: Login with locked_out_user
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("locked out")

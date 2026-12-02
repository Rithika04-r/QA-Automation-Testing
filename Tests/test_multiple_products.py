from playwright.sync_api import sync_playwright

def test_add_multiple_products():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.locator("#add-to-cart-sauce-labs-backpack").click()
        page.locator("#add-to-cart-sauce-labs-bike-light").click()

        cart_count = page.locator(".shopping_cart_badge").inner_text()

        assert cart_count == "2"

        print("Multiple products added successfully!")

        browser.close()

from playwright.sync_api import sync_playwright

def test_product_sorting():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.locator(".product_sort_container").select_option("lohi")

        selected = page.locator(
            ".product_sort_container"
        ).input_value()

        assert selected == "lohi"

        print("Product sorting test passed!")

        browser.close()

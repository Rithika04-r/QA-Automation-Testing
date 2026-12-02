from playwright.sync_api import sync_playwright


def test_successful_checkout():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(
            "https://www.saucedemo.com/",
            wait_until="domcontentloaded",
            timeout=60000
        )

        # Login
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        # Add product
        page.locator("#add-to-cart-sauce-labs-backpack").click()

        # Open cart
        page.locator(".shopping_cart_link").click()

        # Checkout
        page.locator("#checkout").click()

        # Enter customer details
        page.locator("#first-name").fill("Rithika")
        page.locator("#last-name").fill("M")
        page.locator("#postal-code").fill("625531")

        page.locator("#continue").click()

        # Verify order summary
        assert page.locator(".cart_item").count() == 1

        # Finish order
        page.locator("#finish").click()

        # Verify successful order
        assert page.locator(".complete-header").inner_text() == "Thank you for your order!"

        print("Checkout test passed!")

        browser.close()

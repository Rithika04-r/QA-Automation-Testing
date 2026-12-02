import pytest

@pytest.mark.asyncio
async def test_add_product_to_cart(page):
    await page.goto("https://www.saucedemo.com/")

    await page.locator("#user-name").fill("standard_user")
    await page.locator("#password").fill("secret_sauce")
    await page.locator("#login-button").click()

    await page.locator("#add-to-cart-sauce-labs-backpack").click()

    cart_badge = page.locator(".shopping_cart_badge")

    assert await cart_badge.inner_text() == "1"
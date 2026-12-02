import pytest


@pytest.mark.asyncio
async def test_product_details(page):

    await page.goto("https://www.saucedemo.com/")

    await page.locator("#user-name").fill("standard_user")
    await page.locator("#password").fill("secret_sauce")
    await page.locator("#login-button").click()

    await page.locator(".inventory_item_name").first.click()

    await page.locator(".inventory_details_name").wait_for(
        state="visible"
    )

    product_name = await page.locator(
        ".inventory_details_name"
    ).inner_text()

    assert product_name == "Sauce Labs Backpack"
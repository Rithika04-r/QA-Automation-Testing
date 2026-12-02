import pytest

@pytest.mark.asyncio
async def test_valid_login(page):
    await page.goto("https://www.saucedemo.com/")

    await page.locator("#user-name").fill("standard_user")
    await page.locator("#password").fill("secret_sauce")

    await page.locator("#login-button").click()

    assert "inventory" in page.url
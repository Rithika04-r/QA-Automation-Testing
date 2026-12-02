
import pytest


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "username,password",
    [
        ("wrong_user", "secret_sauce"),
        ("standard_user", "wrong_password"),
        ("", ""),
    ]
)
async def test_invalid_login(page, username, password):

    await page.goto("https://www.saucedemo.com/")

    await page.locator("#user-name").fill(username)
    await page.locator("#password").fill(password)

    await page.locator("#login-button").click()

    error_message = page.locator("[data-test='error']")

    await error_message.wait_for(state="visible")

    assert await error_message.is_visible()

import pytest_asyncio
from playwright.async_api import async_playwright


@pytest_asyncio.fixture
async def page():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=["--ignore-certificate-errors"]
        )

        context = await browser.new_context(
            ignore_https_errors=True
        )

        page = await context.new_page()

        yield page

        await page.wait_for_timeout(3000)
        await browser.close()

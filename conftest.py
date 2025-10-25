import pytest_asyncio
from playwright.async_api import async_playwright

@pytest_asyncio.fixture(params=["chromium"])
# @pytest_asyncio.fixture(params=["chromium", "firefox", "webkit"])
async def page(request):
    playwright = await async_playwright().start()
    browser_type = getattr(playwright, request.param)
    browser = await browser_type.launch(headless=True)
    context = await browser.new_context()
    page = await context.new_page()
    yield page
    await browser.close()
    await playwright.stop()

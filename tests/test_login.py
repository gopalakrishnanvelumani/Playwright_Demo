import pytest
from pages.login_page import LoginPage
from playwright.async_api import expect

# BASE_URL = "https://clickinsighttest.xerago.com/login"
BASE_URL = "https://www.google.com/"


@pytest.mark.asyncios
async def test_TC00001_valid_login(page):
    login_page = LoginPage(page)
    await login_page.navigate(BASE_URL)
    # await login_page.login("admin", "CIadmin@2025")
    # title = await login_page.pageTitle()
    # assert "Conversational BI" in title

@pytest.mark.asyncio
async def test_TC00002_Invalid_login(page):
    login_page = LoginPage(page)
    await login_page.navigate(BASE_URL)
    # await login_page.login("admin", "CIadmin@202")
    # error_message = await login_page.Invalid_credentials()
    # await expect(error_message).to_be_visible()

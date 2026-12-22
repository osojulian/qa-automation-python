import pytest
from playwright.sync_api import Page

from pages.playwright.inventory_page import InventoryPage
from pages.playwright.login_page import LoginPage


@pytest.fixture
def inventory_page(page: Page, sauce_credentials):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(sauce_credentials["username"], sauce_credentials["password"])

    return InventoryPage(page)

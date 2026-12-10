import pytest
from playwright.sync_api import Page

from pages.playwright.login_page import LoginPage
from pages.playwright.inventory_page import InventoryPage


@pytest.fixture
def inventory_page(page: Page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    return InventoryPage(page)

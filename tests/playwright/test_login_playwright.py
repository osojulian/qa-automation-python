import re
from pages.playwright.login_page import LoginPage
from playwright.sync_api import Page, expect


def test_login_successful(page: Page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile(r".*inventory\.html"))

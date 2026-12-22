import re

import pytest
from playwright.sync_api import Page, expect

from pages.playwright.login_page import LoginPage


def test_login_successful(page: Page, sauce_credentials):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(sauce_credentials["username"], sauce_credentials["password"])

    expect(page).to_have_url(re.compile(r".*inventory\.html"))


@pytest.mark.parametrize(
    "username, password, expected_message",
    [
        (
            "locked_out_user",
            "secret_sauce",
            "Epic sadface: Sorry, this user has been locked out.",
        ),
        (
            "standard_user",
            "test",
            "Epic sadface: Username and password do not match any user in this service",
        ),
        ("standard_user", "", "Epic sadface: Password is required"),
        ("", "secret_sauce", "Epic sadface: Username is required"),
    ],
    ids=["locked_user", "wrong_password", "empty_password", "empty_username"],
)
def test_login_invalid(page: Page, username, password, expected_message):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(username, password)

    expect(login_page.error_message).to_have_text(expected_message)

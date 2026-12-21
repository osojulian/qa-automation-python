import os

import pytest
from selenium import webdriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

    options.add_experimental_option(
        "prefs",
        {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    # Open the browser
    driver = webdriver.Chrome(options=options)

    # Hand the driver to the test; teardown runs after it finishes
    yield driver

    # Teardown, Close the driver
    driver.quit()


@pytest.fixture
def inventory_page(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    return InventoryPage(driver)

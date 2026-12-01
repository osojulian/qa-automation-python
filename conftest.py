import os
import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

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

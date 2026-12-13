from playwright.sync_api import Page
from pages.playwright.checkout_overview_page import CheckoutOverviewPage


class CheckoutPage:

    def __init__(self, page: Page):

        self.page = page
        self.first_name = self.page.locator("[data-test='firstName']")
        self.last_name = self.page.locator("[data-test='lastName']")
        self.postal_code = self.page.locator("[data-test='postalCode']")
        self.continue_button = self.page.locator("[data-test='continue']")
        self.error_message = self.page.locator("[data-test='error']")

    def fill_information(self, first_name, last_name, postal_code):

        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    def go_to_checkout_overview(self):

        self.continue_button.click()
        return CheckoutOverviewPage(self.page)

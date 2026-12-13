from playwright.sync_api import Page


class CheckoutPage:

    def __init__(self, page: Page):

        self.page = page
        self.first_name = self.page.locator("[data-test='firstName']")
        self.last_name = self.page.locator("[data-test='lastName']")
        self.postal_code = self.page.locator("[data-test='postalCode']")
        self.continue_button = self.page.locator("[data-test='continue']")
        self.error_message = self.page.locator("[data-test='error']")

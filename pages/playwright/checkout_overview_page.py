from playwright.sync_api import Page

from pages.playwright.checkout_complete_page import CheckoutCompletePage


class CheckoutOverviewPage:

    def __init__(self, page: Page):

        self.page = page
        self.product_name = self.page.locator("[data-test='inventory-item-name']")
        self.finish_button = self.page.locator("[data-test='finish']")

    def go_to_checkout_complete(self):

        self.finish_button.click()
        return CheckoutCompletePage(self.page)

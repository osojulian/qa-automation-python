from playwright.sync_api import Page

from pages.playwright.checkout_page import CheckoutPage


class CartPage:

    def __init__(self, page: Page):

        self.page = page
        self.product_name = self.page.locator("[data-test='inventory-item-name']")
        self.checkout_button = self.page.locator("[data-test='checkout']")

    def go_to_checkout(self):

        self.checkout_button.click()
        return CheckoutPage(self.page)

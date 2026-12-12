from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):

        self.page = page
        self.product_product = self.page.locator("[data-test='inventory-item-name']")
        self.checkout_button = self.page.locator("[data-test='checkout']")


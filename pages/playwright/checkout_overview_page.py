from playwright.sync_api import Page


class CheckoutOverviewPage:

    def __init__(self, page: Page):

        self.page = page
        self.product_name = self.page.locator("[data-test='inventory-item-name']")
        self.finish_button = self.page.locator("[data-test='finish']")

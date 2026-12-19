from playwright.sync_api import Page

from pages.playwright.cart_page import CartPage


class InventoryPage:

    def __init__(self, page: Page):

        self.page = page
        self.badge_cart = self.page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = self.page.locator("[data-test='shopping-cart-link']")

    def add_product_to_cart(self, product):

        self.page.locator(f"[data-test='add-to-cart-{product}']").click()

    def remove_product_from_cart(self, product):

        self.page.locator(f"[data-test='remove-{product}']").click()

    def go_to_cart(self):

        self.cart_link.click()
        return CartPage(self.page)

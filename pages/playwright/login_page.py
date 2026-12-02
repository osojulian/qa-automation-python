from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):

        self.page = Page
        self.username = self.page.locator("#user-name")
        self.password = self.page.locator("#password")
        self.login_button = self.page.locator("#login-button")
        self.error_message = self.page.locator("h3[data-test='error']")

    def open(self):
        self.page.goto("/")

    def login(self, username, password):

        self.username.fill(username)

        self.password.fill(password)

        self.login_button.click()

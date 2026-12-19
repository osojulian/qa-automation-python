from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver, timeout=10):

        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):

        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):

        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):

        self.find(locator).send_keys(text)

    def get_text(self, locator):

        return self.find(locator).text

    def find_all(self, locator):

        return self.wait.until(EC.visibility_of_all_elements_located(locator))


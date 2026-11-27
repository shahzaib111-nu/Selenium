from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.config import EXPLICIT_WAIT


class BasePage:
    """Common actions every page can use. Each page class inherits from this."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    # ---------------- Navigation ----------------

    def open(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def get_url(self):
        return self.driver.current_url

    # ---------------- Finding elements ----------------

    def get_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_displayed(self, locator):
        return self.get_element(locator).is_displayed()

    def is_enabled(self, locator):
        return self.get_element(locator).is_enabled()

    def is_selected(self, locator):
        return self.get_element(locator).is_selected()

    # ---------------- Actions ----------------

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    def clear(self, locator):
        self.get_element(locator).clear()

    # ---------------- Reading values ----------------

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_value(self, locator):
        """Current value of an input box (what the user typed)."""
        return self.get_element(locator).get_attribute("value")

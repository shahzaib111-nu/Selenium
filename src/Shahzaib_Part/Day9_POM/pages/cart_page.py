from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_LIST = (By.CLASS_NAME, "cart_list")

    def is_cart_displayed(self):
        return self.is_displayed(self.CART_LIST)

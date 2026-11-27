from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """The products page you see after logging in."""

    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    BACKPACK_ADD_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_inventory_displayed(self):
        return self.is_displayed(self.INVENTORY_LIST)

    def add_backpack_to_cart(self):
        self.click(self.BACKPACK_ADD_BUTTON)

    def open_cart(self):
        self.click(self.CART_LINK)

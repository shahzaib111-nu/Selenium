import pytest

from pages.cart_page import CartPage


@pytest.mark.checkout
@pytest.mark.regression
def test_add_backpack_to_cart(inventory_page, driver):
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)

    assert cart_page.is_cart_displayed(), "Cart page did not open"

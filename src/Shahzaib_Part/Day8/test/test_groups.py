import pytest
from selenium.webdriver.common.by import By


@pytest.mark.smoke
@pytest.mark.login
def test_login(driver):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url


@pytest.mark.smoke
@pytest.mark.regression
def test_product_page(driver):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert driver.find_element(
        By.CLASS_NAME, "inventory_list"
    ).is_displayed()


@pytest.mark.checkout
@pytest.mark.regression
def test_checkout_page(driver):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    assert driver.find_element(
        By.CLASS_NAME, "cart_list"
    ).is_displayed()
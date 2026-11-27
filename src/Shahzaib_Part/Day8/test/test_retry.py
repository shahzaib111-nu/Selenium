import pytest
from selenium.webdriver.common.by import By


# Retry this test 2 times if it fails
@pytest.mark.flaky(reruns=2, reruns_delay=1)
def test_login(driver):

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secre_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url


# Retry this test 3 times if it fails
@pytest.mark.flaky(reruns=3, reruns_delay=2)
def test_product_page(driver):

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert driver.find_element(
        By.CLASS_NAME, "inventory_list"
    ).is_displayed()


# Test without retry
def test_homepage(driver):

    driver.get("https://www.saucedemo.com/")

    assert "Swag Labs" in driver.title
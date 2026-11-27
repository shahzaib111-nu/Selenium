"""
Grid - SauceDemo Practice on Chrome
Login, product checks, add to cart, cart check, screenshot and navigation.
Runs in Chrome on the Windows 11 Grid node.
"""

import os

from selenium.webdriver.common.by import By

SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")


# chrome_driver (Chrome on the Windows 11 Grid node) comes from conftest.py

def test_saucedemo_chrome(chrome_driver):
    driver = chrome_driver
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    print("Browser:", driver.capabilities["browserName"])
    print("Platform:", driver.capabilities["platformName"])

    # 1. Open website
    driver.get("https://www.saucedemo.com/")
    assert driver.title == "Swag Labs", "SauceDemo title is wrong"

    # 2. Locate username and password using locators
    username = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.ID, "password")

    # 3. Enter credentials
    username.send_keys("standard_user")
    password.send_keys("secret_sauce")

    # 4. Verify entered values
    assert username.get_attribute("value") == "standard_user"
    assert password.get_attribute("value") == "secret_sauce"

    # 5. Locate and click login
    login_button = driver.find_element(By.ID, "login-button")
    assert login_button.is_enabled(), "Login button is disabled"
    login_button.click()

    # 6. Verify URL and heading
    assert "inventory.html" in driver.current_url

    heading = driver.find_element(By.CLASS_NAME, "title")

    assert heading.is_displayed()
    assert heading.text == "Products"

    # 7. Count products
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")

    assert len(products) >= 5

    print("Total products:", len(products))

    # 8. Find Bike Light using relative XPath
    bike_light = driver.find_element(
        By.XPATH,
        "//div[@class='inventory_item']"
        "[.//div[text()='Sauce Labs Bike Light']]"
    )

    # 9. Extract product information
    name = bike_light.find_element(By.CLASS_NAME, "inventory_item_name").text
    price = bike_light.find_element(By.CLASS_NAME, "inventory_item_price").text

    print("Product:", name)
    print("Price:", price)

    assert name == "Sauce Labs Bike Light", "Wrong product found"
    assert price.startswith("$"), "Price format is wrong"

    # 10. Click Add to Cart
    add_button = bike_light.find_element(By.CSS_SELECTOR, "button.btn_inventory")
    assert add_button.is_displayed(), "Add to cart button is not visible"

    add_button.click()

    # 11. Verify cart badge
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")

    assert cart_badge.text == "1"

    # 12. Open cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    assert "cart.html" in driver.current_url

    # 13. Verify product in cart
    cart_product = driver.find_element(By.CLASS_NAME, "inventory_item_name")

    assert cart_product.text == "Sauce Labs Bike Light"

    print("Cart verification passed!")

    # 14. Screenshot (saved on this computer, in Grid/screenshots)
    screenshot = os.path.join(SCREENSHOT_DIR, "saucedemo_chrome.png")
    driver.save_screenshot(screenshot)
    assert os.path.exists(screenshot), "Screenshot not saved"

    # 15. Browser navigation
    driver.back()
    assert "inventory.html" in driver.current_url

    driver.forward()
    assert "cart.html" in driver.current_url

    # 16. Checkout
    driver.find_element(By.ID, "checkout").click()
    assert "checkout-step-one.html" in driver.current_url, "Checkout page did not open"

    driver.refresh()
    assert "checkout-step-one.html" in driver.current_url, "Refresh left the checkout page"

    print("Practice 1 completed!")

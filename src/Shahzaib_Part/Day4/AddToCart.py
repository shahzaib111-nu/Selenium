from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# ---------------- Setup ----------------
options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    # Part 1: Login
    driver.get("https://www.saucedemo.com/")

    username = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.ID, "password")

    username.send_keys("standard_user")
    password.send_keys("secret_sauce")

    # Verify entered values
    assert username.get_attribute("value") == "standard_user"
    assert password.get_attribute("value") == "secret_sauce"

    login_button = driver.find_element(By.ID, "login-button")
    assert login_button.is_displayed()
    assert login_button.is_enabled()

    login_button.click()

    # Verify inventory page
    assert "inventory.html" in driver.current_url

    heading = driver.find_element(By.CLASS_NAME, "title")
    assert heading.text == "Products"

    print("Login successful!")

    # Part 2: Extract all products
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")

    print("Total Products:", len(products))

    assert len(products) >= 1

    for product in products:
        name = product.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

        price = product.find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text

        print("Product:", name)
        print("Price:", price)
        print("--------------------")

    # Part 3: Find specific product
    target_product = None

    for product in products:
        name = product.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

        if name == "Sauce Labs Backpack":
            target_product = product
            break

    assert target_product is not None

    product_name = target_product.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    product_price = target_product.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    add_button = target_product.find_element(
        By.CSS_SELECTOR, "button.btn_inventory"
    )

    assert add_button.is_displayed()
    assert add_button.is_enabled()

    add_button.click()

    assert product_name == "Sauce Labs Backpack"

    # Verify cart badge
    cart_badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    )

    assert cart_badge.text == "1"

    print("Product added successfully!")

    # Part 4: Cart verification
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    assert "cart.html" in driver.current_url

    cart_product = driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    )

    cart_price = driver.find_element(
        By.CLASS_NAME, "inventory_item_price"
    )

    assert cart_product.text == "Sauce Labs Backpack"
    assert cart_price.text == product_price

    print("Cart Product:", cart_product.text)
    print("Cart Price:", cart_price.text)
    print("Cart verification successful!")

    # Take screenshot
    driver.save_screenshot("day4_cart.png")

    print("Screenshot saved successfully!")

finally:
    driver.quit()

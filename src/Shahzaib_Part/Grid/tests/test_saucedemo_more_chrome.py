"""
Grid - More SauceDemo test cases on Chrome
Login errors, sorting, cart add/remove, checkout, product page and logout.
Each test gets its own fresh Chrome on the Windows 11 Grid node (chrome_driver in conftest.py).
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

URL = "https://www.saucedemo.com/"


# ---------------- Helper ----------------

def login(driver, username="standard_user", password="secret_sauce"):
    driver.get(URL)
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def get_error(driver):
    return driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text


# ---------------- Login ----------------

def test_valid_login(chrome_driver):
    login(chrome_driver)

    assert "inventory.html" in chrome_driver.current_url
    assert chrome_driver.find_element(By.CLASS_NAME, "title").text == "Products"


def test_invalid_password(chrome_driver):
    login(chrome_driver, password="wrong_password")

    assert "Username and password do not match" in get_error(chrome_driver)
    assert "inventory.html" not in chrome_driver.current_url


def test_locked_out_user(chrome_driver):
    login(chrome_driver, username="locked_out_user")

    assert "Sorry, this user has been locked out" in get_error(chrome_driver)


def test_empty_username(chrome_driver):
    login(chrome_driver, username="")

    assert get_error(chrome_driver) == "Epic sadface: Username is required"


def test_empty_password(chrome_driver):
    login(chrome_driver, password="")

    assert get_error(chrome_driver) == "Epic sadface: Password is required"


# ---------------- Sorting ----------------

def test_sort_price_low_to_high(chrome_driver):
    login(chrome_driver)

    Select(chrome_driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("lohi")

    prices = [
        float(p.text.replace("$", ""))
        for p in chrome_driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    ]
    print("Prices:", prices)

    assert prices == sorted(prices), "Prices are not sorted low to high"


def test_sort_name_z_to_a(chrome_driver):
    login(chrome_driver)

    Select(chrome_driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("za")

    names = [n.text for n in chrome_driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
    print("Names:", names)

    assert names == sorted(names, reverse=True), "Names are not sorted Z to A"


# ---------------- Cart ----------------

def test_add_multiple_items_to_cart(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()

    assert chrome_driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "3"

    chrome_driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    cart_items = chrome_driver.find_elements(By.CLASS_NAME, "cart_item")

    assert len(cart_items) == 3, "Cart should have 3 items"


def test_remove_item_from_cart(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    assert chrome_driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "1"

    chrome_driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    badges = chrome_driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    assert len(badges) == 0, "Cart badge should disappear after removing the item"


# ---------------- Product page ----------------

def test_open_product_details(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.LINK_TEXT, "Sauce Labs Backpack").click()

    assert "inventory-item.html" in chrome_driver.current_url
    assert chrome_driver.find_element(By.CLASS_NAME, "inventory_details_name").text == "Sauce Labs Backpack"
    assert chrome_driver.find_element(By.CLASS_NAME, "inventory_details_price").text.startswith("$")

    chrome_driver.find_element(By.ID, "back-to-products").click()
    assert "inventory.html" in chrome_driver.current_url


# ---------------- Checkout ----------------

def test_checkout_missing_first_name(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    chrome_driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    chrome_driver.find_element(By.ID, "checkout").click()

    chrome_driver.find_element(By.ID, "continue").click()

    assert get_error(chrome_driver) == "Error: First Name is required"


def test_complete_checkout(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    chrome_driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    chrome_driver.find_element(By.ID, "checkout").click()

    # Step one: your information
    chrome_driver.find_element(By.ID, "first-name").send_keys("Shahzaib")
    chrome_driver.find_element(By.ID, "last-name").send_keys("Zia")
    chrome_driver.find_element(By.ID, "postal-code").send_keys("54000")
    chrome_driver.find_element(By.ID, "continue").click()

    # Step two: overview
    assert "checkout-step-two.html" in chrome_driver.current_url
    total = chrome_driver.find_element(By.CLASS_NAME, "summary_total_label").text
    print("Order total:", total)
    assert total.startswith("Total: $")

    chrome_driver.find_element(By.ID, "finish").click()

    # Complete
    assert "checkout-complete.html" in chrome_driver.current_url
    assert chrome_driver.find_element(By.CLASS_NAME, "complete-header").text == "Thank you for your order!"


# ---------------- Logout ----------------

def test_logout(chrome_driver):
    login(chrome_driver)

    chrome_driver.find_element(By.ID, "react-burger-menu-btn").click()
    chrome_driver.implicitly_wait(5)  # menu slides in
    chrome_driver.find_element(By.ID, "logout_sidebar_link").click()

    assert chrome_driver.current_url == URL
    assert chrome_driver.find_element(By.ID, "login-button").is_displayed()

"""
Day 2 - Locators
Log in to SauceDemo using CSS selectors and add the backpack to the cart.
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By

# ---------------- Setup ----------------
options = Options()
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)
driver.get("https://www.saucedemo.com/")
assert driver.title == "Swag Labs", "SauceDemo title is wrong"

# ---------------- Login ----------------
driver.find_element(By.CSS_SELECTOR, "#user-name").send_keys("standard_user")
driver.find_element(By.CSS_SELECTOR, "#password").send_keys("secret_sauce")

assert driver.find_element(By.CSS_SELECTOR, "#user-name").get_attribute("value") == "standard_user", "Username not entered"
assert driver.find_element(By.CSS_SELECTOR, "#password").get_attribute("value") == "secret_sauce", "Password not entered"

driver.find_element(By.CSS_SELECTOR, "#login-button").click()
assert "inventory.html" in driver.current_url, "Login failed"

input("Press Enter to continue")

# ---------------- Add to cart ----------------
driver.find_element(By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack").click()
assert driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge").text == "1", "Cart badge is not 1"

print(driver.title)
input("Press Enter to close")

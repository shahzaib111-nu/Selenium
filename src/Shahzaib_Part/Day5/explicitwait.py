from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------------- Setup ----------------
options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    driver.get("https://www.saucedemo.com/")

    # Create explicit wait
    wait = WebDriverWait(driver, 10)

    # Wait until username is visible
    username = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )

    username.send_keys("standard_user")

    # Wait until password is visible
    password = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "password")
        )
    )

    password.send_keys("secret_sauce")

    # Wait until login button is clickable
    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "login-button")
        )
    )

    login_button.click()

    # Wait until products heading is visible
    heading = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "title")
        )
    )

    assert heading.text == "Products"

    print("Login successful!")

finally:
    driver.quit()

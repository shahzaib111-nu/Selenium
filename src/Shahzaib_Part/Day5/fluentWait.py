from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
# ---------------- Setup ----------------
options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(
        driver,
        timeout=20,
        poll_frequency=2,
        ignored_exceptions=[NoSuchElementException]
    )

    username = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )

    username.send_keys("standard_user")

    print("Username entered!")

finally:
    driver.quit()
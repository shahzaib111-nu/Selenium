"""
Day 2 - Google Scholar Search
Open Google Scholar, search for a specific book and click on that book.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

os.makedirs("screenshots", exist_ok=True)

BOOK_NAME = "Introduction to Algorithms"

# ---------------- Setup ----------------
options = Options()
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # ---------------- Open Google Scholar ----------------
    driver.get("https://scholar.google.com/")

    # ---------------- Search for the book ----------------
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys(BOOK_NAME)
    search_box.send_keys(Keys.RETURN)
    # ---------------- Click on the book link ----------------
    input("Press Enter to click on the book link...")

    # ---------------- Take a screenshot of the book page ----------------
    driver.save_screenshot("screenshots/book_page.png")
finally:
    driver.quit()
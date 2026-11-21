"""
Day 1 - First Script
Open Google and print the title.
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# ---------------- Setup ----------------
options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

# ---------------- Test ----------------
driver.get("https://www.google.com")

print(driver.title)
assert "Google" in driver.title, "Google title is wrong"

# ---------------- Teardown ----------------
driver.quit()

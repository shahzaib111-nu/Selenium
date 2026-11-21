"""
Day 1 - Open Firefox
Open SauceDemo, then open a new tab.
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# ---------------- Setup ----------------
options = Options()
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

# ---------------- SauceDemo ----------------
driver.get("https://www.saucedemo.com/")

print(driver.title)

print(driver.title)

assert driver.title == "Swag Labs", "SauceDemo title is wrong"
assert "saucedemo.com" in driver.current_url, "Not on SauceDemo"

# ---------------- New tab ----------------
driver.switch_to.new_window('tab')
assert len(driver.window_handles) == 2, "New tab was not opened"

driver.get("https://www.googlescholar.com")

print(driver.title)
input("Press Enter to close the browser...")

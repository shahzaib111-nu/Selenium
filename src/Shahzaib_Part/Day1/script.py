"""
Day 1 - First Script
Open Google and print the title.
"""

from selenium import webdriver

# ---------------- Setup ----------------

driver = webdriver.Chrome()

# ---------------- Test ----------------
driver.get("https://scholar.google.com/")

print(driver.title)
assert "Google" in driver.title, "Google title is wrong"

# ---------------- Teardown ----------------
driver.quit()

"""
Day 1 - Browser Page Switch
Move between Google and python.org with back/forward/refresh.
"""

from selenium import webdriver
import selenium.webdriver.firefox.options as Options

# ---------------- Setup ----------------
options = Options.Options()
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

# ---------------- Open pages ----------------
driver.get("https://www.google.com")
print(driver.title)
assert "Google" in driver.title, "Google title is wrong"

driver.get("https://www.python.org")
print(driver.title)
assert "Python" in driver.title, "python.org title is wrong"

# ---------------- Browser navigation ----------------
driver.back()
assert "google" in driver.current_url, "Back did not return to Google"

driver.forward()
assert "python.org" in driver.current_url, "Forward did not go to python.org"

driver.refresh()
assert "python.org" in driver.current_url, "Refresh left python.org"

# ---------------- Teardown ----------------
driver.quit()

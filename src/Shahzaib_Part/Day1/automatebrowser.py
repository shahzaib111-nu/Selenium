"""
Day 1 - Automate Browser
Open python.org and Google, read browser info, and use back/forward/refresh.
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# ---------------- Setup ----------------
# Configure Firefox
options = Options()

# Only use this if this is the verified Firefox executable
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

# Launch browser
driver = webdriver.Firefox(options=options)

# ---------------- Python website ----------------
# Open Python website
driver.get("https://www.python.org")

assert "Python" in driver.title, "python.org title is wrong"
assert "python.org" in driver.current_url, "Not on python.org"

# Get browser information
print("Title:", driver.title)
print("URL:", driver.current_url)
print("Browser:", driver.name)
print("HTML:", driver.page_source[:300])

assert driver.name == "firefox", "Browser is not Firefox"
assert len(driver.page_source) > 0, "Page source is empty"

# ---------------- Google ----------------
# Open Google
driver.get("https://www.google.com")

assert "Google" in driver.title, "Google title is wrong"

# ---------------- Browser navigation ----------------
driver.back()
assert "python.org" in driver.current_url, "Back did not return to python.org"

driver.forward()
assert "google" in driver.current_url, "Forward did not go to Google"

driver.refresh()
assert "google" in driver.current_url, "Refresh left the Google page"

input("Press Enter to close browser...")

# ---------------- Teardown ----------------
# Terminate session
driver.quit()

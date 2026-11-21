"""
Day 4 - Search Automation
Type in Google search, read the suggestions and pick one with "Python".
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By

# ---------------- Setup ----------------
firefox_options = Options()

firefox_options.binary_location = (
    "/snap/firefox/current/usr/lib/firefox/firefox"
)

driver = webdriver.Firefox(options=firefox_options)

try:
    # ---------------- Open Google ----------------
    driver.get("https://www.google.com/")
    assert "Google" in driver.title, "Google title is wrong"

    # ---------------- Type in search box ----------------
    search_box = driver.find_element(
        By.CLASS_NAME, "gLFyf"
    )
    assert search_box.is_displayed(), "Search box is not visible"

    search_box.send_keys("Pyt")
    assert search_box.get_attribute("value") == "Pyt", "Search text not entered"

    input("Press Enter to continue...")

    # ---------------- Suggestions ----------------
    suggestions = driver.find_elements(
        By.CLASS_NAME, "wM6W7d"
    )

    print("Suggestions found:", len(suggestions))
    assert len(suggestions) > 0, "No suggestions shown"

    for suggestion in suggestions:
        print(suggestion.text)

        if "Python" in suggestion.text:
            suggestion.click()
            break

    input("Press Enter to continue...")

    # ---------------- Submit ----------------
    search_box.submit()
    input("Press Enter to continue...")

finally:
    # ---------------- Teardown ----------------
    driver.quit()

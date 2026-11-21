"""
Day 2 - The Internet Demo
Checkbox state, Remove/Add buttons, screenshot and browser navigation.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
import os

os.makedirs("screenshots", exist_ok=True)

# ---------------- Setup ----------------
options = Options()
options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    # 1. Open Dynamic Controls
    driver.get(
        "https://the-internet.herokuapp.com/checkboxes"
    )
    assert "the-internet.herokuapp.com" in driver.current_url, "Page did not open"

    # 2. Locate checkbox
    checkbox = driver.find_element(By.CSS_SELECTOR, "input[text()='checkbox1']")
    assert checkbox.is_displayed(), "Checkbox is not visible"

    # 3. Verify checkbox state
    print("Initially selected:", checkbox.is_selected())
    input("Press Enter to continue...")

    # 4. Select checkbox if not selected
    if not checkbox.is_selected():
        checkbox.click()

    print("After clicking:", checkbox.is_selected())
    assert checkbox.is_selected() == True

    # 5. Inspect checkbox attributes
    print("Checkbox ID:", checkbox.get_attribute("id"))
    print("Checkbox type:", checkbox.get_attribute("type"))
    assert checkbox.get_attribute("type") == "checkbox", "Element is not a checkbox"

    # 6. Locate Remove button using XPath
    remove_button = driver.find_element(
        By.XPATH, "//button[text()='Remove']"
    )
    assert remove_button.is_displayed(), "Remove button is not visible"
    assert remove_button.is_enabled(), "Remove button is disabled"

    print(
        "Remove button color:",
        remove_button.value_of_css_property("color")
    )

    # 7. Click Remove
    remove_button.click()

    # 8. Verify checkbox is no longer present
    checkboxes = driver.find_elements(By.ID, "checkbox")

    assert len(checkboxes) == 0

    print("Checkbox removed!")

    # 9. Locate Add button and click
    add_button = driver.find_element(
        By.XPATH, "//button[text()='Add']"
    )
    assert add_button.is_displayed(), "Add button is not visible"

    add_button.click()

    # 10. Locate the new checkbox
    checkbox = driver.find_element(By.ID, "checkbox")

    # 11. Verify checkbox is visible
    assert checkbox.is_displayed()

    print("Checkbox returned!")

    # 12. Verify state
    print("Selected after adding:", checkbox.is_selected())

    # 13. Screenshot
    driver.save_screenshot(
        "screenshots/dynamic_controls.png"
    )
    assert os.path.exists("screenshots/dynamic_controls.png"), "Screenshot not saved"

    # 14. Browser navigation
    driver.back()
    driver.forward()
    driver.refresh()

    print("Practice 2 completed!")

finally:
    # ---------------- Teardown ----------------
    driver.quit()

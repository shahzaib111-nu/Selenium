"""
Day 4 - Web Form Elements
Text box, password, text area, radio, checkbox, dropdown, datalist,
date picker, file upload and submit on the Selenium web form.
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# ---------------- Setup ----------------
options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    driver.get(
        "https://www.selenium.dev/selenium/web/web-form.html"
    )
    assert driver.title == "Web form", "Web form page did not open"

    # ---------------- Text box ----------------
    text_box = driver.find_element(By.ID, "my-text-id")

    # Enter text
    text_box.send_keys("Shahzaib")
    assert text_box.get_attribute("value") == "Shahzaib", "Text not entered"
    input("Press Enter to continue...")

    # Read entered value
    print(text_box.get_attribute("value"))
    input("Press Enter to continue...")

    # Clear text
    text_box.clear()
    assert text_box.get_attribute("value") == "", "Text box not cleared"
    input("Press Enter to continue...")

    # Enter new text
    text_box.send_keys("Selenium Practice")
    assert text_box.get_attribute("value") == "Selenium Practice"

    # ---------------- Password ----------------
    password_box = driver.find_element(By.NAME, "my-password")
    password_box.send_keys("MySecretPassword")
    assert password_box.get_attribute("value") == "MySecretPassword", "Password not entered"

    # ---------------- Text area ----------------
    text_area = driver.find_element(By.NAME, "my-textarea")
    text_area.send_keys("This is a text area.")
    assert text_area.get_attribute("value") == "This is a text area.", "Text area not filled"

    # ---------------- Radio buttons ----------------
    radio_button1 = driver.find_element(By.ID, "my-radio-1")
    radio_button2 = driver.find_element(By.ID, "my-radio-2")

    radio_button1.click()
    print("Radio button 1 selected:", radio_button1.is_selected())
    print("Radio button 2 selected:", radio_button2.is_selected())
    assert radio_button1.is_selected(), "Radio 1 should be selected"
    assert not radio_button2.is_selected(), "Radio 2 should not be selected"
    input("Press Enter to continue...")

    radio_button2.click()
    print("Radio button 1 selected:", radio_button1.is_selected())
    print("Radio button 2 selected:", radio_button2.is_selected())
    assert radio_button2.is_selected(), "Radio 2 should be selected"
    assert not radio_button1.is_selected(), "Radio 1 should not be selected"
    input("Press Enter to continue...")

    # ---------------- Checkbox ----------------
    # Locate checkbox
    checkbox = driver.find_element(By.ID, "my-check-2")
    if not checkbox.is_selected():
        checkbox.click()
    print("Checkbox selected:", checkbox.is_selected())
    assert checkbox.is_selected(), "Checkbox is not selected"

    # ---------------- Dropdown ----------------
    dropdown_element = driver.find_element(By.NAME, "my-select")
    dropdown = Select(dropdown_element)

    dropdown.select_by_visible_text("One")
    assert dropdown.first_selected_option.text == "One", "Dropdown did not select 'One'"
    input("Press Enter to continue...")

    dropdown.select_by_value("2")
    assert dropdown.first_selected_option.get_attribute("value") == "2", "Dropdown did not select value 2"
    input("Press Enter to continue...")

    dropdown.select_by_index(3)
    assert dropdown.first_selected_option.get_attribute("value") == "3", "Dropdown did not select index 3"
    input("Press Enter to continue...")

    # ---------------- Date picker ----------------
    date_picker = driver.find_element(By.NAME, "my-date")
    date_picker.send_keys("2024-06-15")
    assert date_picker.get_attribute("value") == "2024-06-15", "Date not entered"
    input("Press Enter to continue...")

    # ---------------- File upload ----------------
    file_input = driver.find_element(By.NAME, "my-file")
    file_input.send_keys("/home/shahzaib/selenium-python/Day4/testfile.txt")
    assert "testfile.txt" in file_input.get_attribute("value"), "File not uploaded"
    input("Press Enter to continue...")

    # ---------------- Submit the form ----------------
    button = driver.find_element(By.CSS_SELECTOR, ".btn-outline-primary")
    print(button.is_displayed())
    print(button.is_enabled())
    assert button.is_displayed(), "Submit button is not visible"
    assert button.is_enabled(), "Submit button is disabled"
    input("Press Enter to continue...")

    button.click()
    assert "submitted-form" in driver.current_url, "Form was not submitted"

finally:
    # ---------------- Teardown ----------------
    driver.quit()

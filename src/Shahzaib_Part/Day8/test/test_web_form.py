
import os
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


# ---------------- Setup & Teardown ----------------

@pytest.fixture
def driver():
    options = Options()
    options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

    driver = webdriver.Firefox(options=options)
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    yield driver

    driver.quit()


# ---------------- Page Test ----------------

def test_page_title(driver):
    assert driver.title == "Web form", "Web form page did not open"


# ---------------- Text Box ----------------

def test_text_box(driver):
    text_box = driver.find_element(By.ID, "my-text-id")

    text_box.send_keys("Shahzaib")
    assert text_box.get_attribute("value") == "Shahzaib"

    print(text_box.get_attribute("value"))

    text_box.clear()
    assert text_box.get_attribute("value") == ""

    text_box.send_keys("Selenium Practice")
    assert text_box.get_attribute("value") == "Selenium Practice"


# ---------------- Password ----------------

def test_password(driver):
    password_box = driver.find_element(By.NAME, "my-password")

    password_box.send_keys("MySecretPassword")

    assert password_box.get_attribute("value") == "MySecretPassword"


# ---------------- Text Area ----------------

def test_text_area(driver):
    text_area = driver.find_element(By.NAME, "my-textarea")

    text_area.send_keys("This is a text area.")

    assert text_area.get_attribute("value") == "This is a text area."


# ---------------- Radio Buttons ----------------

def test_radio_buttons(driver):
    radio_button1 = driver.find_element(By.ID, "my-radio-1")
    radio_button2 = driver.find_element(By.ID, "my-radio-2")

    radio_button1.click()

    assert radio_button1.is_selected()
    assert not radio_button2.is_selected()

    radio_button2.click()

    assert radio_button2.is_selected()
    assert not radio_button1.is_selected()


# ---------------- Checkbox ----------------

def test_checkbox(driver):
    checkbox = driver.find_element(By.ID, "my-check-2")

    if not checkbox.is_selected():
        checkbox.click()

    assert checkbox.is_selected()


# ---------------- Dropdown ----------------

def test_dropdown(driver):
    dropdown_element = driver.find_element(By.NAME, "my-select")
    dropdown = Select(dropdown_element)

    dropdown.select_by_visible_text("One")
    assert dropdown.first_selected_option.text == "One"

    dropdown.select_by_value("2")
    assert dropdown.first_selected_option.get_attribute("value") == "2"

    dropdown.select_by_index(3)
    assert dropdown.first_selected_option.get_attribute("value") == "3"


# ---------------- Date Picker ----------------

def test_date_picker(driver):
    date_picker = driver.find_element(By.NAME, "my-date")

    date_picker.send_keys("2024-06-15")

    assert date_picker.get_attribute("value") == "2024-06-15"


# ---------------- File Upload ----------------

def test_file_upload(driver):
    file_input = driver.find_element(By.NAME, "my-file")

    file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "testfile.txt")
    file_input.send_keys(file_path)

    assert "testfile.txt" in file_input.get_attribute("value")


# ---------------- Submit Button ----------------

def test_submit_button(driver):
    button = driver.find_element(By.CSS_SELECTOR, ".btn-outline-primary")

    assert button.is_displayed()
    assert button.is_enabled()


# ---------------- Form Submission ----------------

def test_form_submission(driver):
    button = driver.find_element(By.CSS_SELECTOR, ".btn-outline-primary")

    button.click()

    assert "submitted-form" in driver.current_url

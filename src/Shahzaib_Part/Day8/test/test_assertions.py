
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import pytest


# ---------------- Setup & Teardown ----------------

@pytest.fixture
def driver():

    options = Options()
    options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

    driver = webdriver.Firefox(options=options)
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    yield driver

    driver.quit()


# ---------------- Title Assertion ----------------
@pytest.mark.order(3)
def test_page_title(driver):

    assert driver.title == "Web form", "Incorrect page title"


# ---------------- URL Assertion ----------------
@pytest.mark.order(1)
def test_page_url(driver):

    assert "web-form.html" in driver.current_url


# ---------------- Element Visibility ----------------
@pytest.mark.order(2)
def test_textbox_visibility(driver):

    textbox = driver.find_element(By.ID, "my-text-id")

    assert textbox.is_displayed(), "Textbox is not visible"


# ---------------- Element Enabled ----------------

def test_textbox_enabled(driver):

    textbox = driver.find_element(By.ID, "my-text-id")

    assert textbox.is_enabled(), "Textbox is disabled"


# ---------------- Input Value Assertion ----------------

def test_text_input(driver):

    textbox = driver.find_element(By.ID, "my-text-id")

    textbox.send_keys("Shahzaib")

    assert textbox.get_attribute("value") == "Shahzaib", "Incorrect text entered"


# ---------------- Checkbox Assertion ----------------

def test_checkbox(driver):

    checkbox = driver.find_element(By.ID, "my-check-2")

    if not checkbox.is_selected():
        checkbox.click()

    assert checkbox.is_selected(), "Checkbox is not selected"


# ---------------- Radio Assertion ----------------

def test_radio_button(driver):

    radio = driver.find_element(By.ID, "my-radio-1")

    radio.click()

    assert radio.is_selected(), "Radio button is not selected"


# ---------------- Dropdown Assertion ----------------

def test_dropdown(driver):

    from selenium.webdriver.support.ui import Select

    dropdown_element = driver.find_element(By.NAME, "my-select")
    dropdown = Select(dropdown_element)

    dropdown.select_by_visible_text("One")

    assert dropdown.first_selected_option.text == "One", \
        "Incorrect dropdown option selected"


# ---------------- Button Assertions ----------------

def test_submit_button(driver):

    button = driver.find_element(By.CSS_SELECTOR, ".btn-outline-primary")

    assert button.is_displayed(), "Submit button is not visible"
    assert button.is_enabled(), "Submit button is disabled"

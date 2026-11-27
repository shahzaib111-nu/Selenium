import pytest

from pages.web_form_page import WebFormPage
from utils.helpers import get_test_data_path

# Every test in this file gets the "webform" marker
pytestmark = pytest.mark.webform


@pytest.fixture
def form(driver):
    """Opens the web form and returns its page object."""
    page = WebFormPage(driver)
    page.load()
    return page


# ---------------- Page ----------------

def test_page_title(form):
    assert form.get_title() == "Web form", "Web form page did not open"


def test_page_url(form):
    assert "web-form.html" in form.get_url()


# ---------------- Text Box ----------------

def test_textbox_visible(form):
    assert form.is_displayed(form.TEXT_BOX), "Textbox is not visible"


def test_textbox_enabled(form):
    assert form.is_enabled(form.TEXT_BOX), "Textbox is disabled"


def test_text_box(form):
    form.enter_text("Shahzaib")
    assert form.get_text_value() == "Shahzaib"

    form.clear_text()
    assert form.get_text_value() == ""

    form.enter_text("Selenium Practice")
    assert form.get_text_value() == "Selenium Practice"


# ---------------- Password & Text Area ----------------

def test_password(form):
    form.enter_password("MySecretPassword")
    assert form.get_password_value() == "MySecretPassword"


def test_text_area(form):
    form.enter_text_area("This is a text area.")
    assert form.get_text_area_value() == "This is a text area."


# ---------------- Radio Buttons & Checkbox ----------------

def test_radio_buttons(form):
    form.select_radio_1()
    assert form.is_radio_1_selected()
    assert not form.is_radio_2_selected()

    form.select_radio_2()
    assert form.is_radio_2_selected()
    assert not form.is_radio_1_selected()


def test_checkbox(form):
    form.check_checkbox()
    assert form.is_checkbox_checked(), "Checkbox is not selected"


# ---------------- Dropdown ----------------

def test_dropdown(form):
    form.select_by_text("One")
    assert form.get_selected_text() == "One"

    form.select_by_value("2")
    assert form.get_selected_value() == "2"

    form.select_by_index(3)
    assert form.get_selected_value() == "3"


# ---------------- Date Picker & File Upload ----------------

def test_date_picker(form):
    form.enter_date("2024-06-15")
    assert form.get_date_value() == "2024-06-15"


def test_file_upload(form):
    form.upload_file(get_test_data_path("testfile.txt"))
    assert "testfile.txt" in form.get_uploaded_file_value()


# ---------------- Submit ----------------

def test_submit_button(form):
    assert form.is_submit_visible(), "Submit button is not visible"
    assert form.is_submit_enabled(), "Submit button is disabled"


def test_form_submission(form):
    form.submit()
    assert "submitted-form" in form.get_url()

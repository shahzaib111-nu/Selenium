from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from utils.config import WEB_FORM_URL


class WebFormPage(BasePage):
    """Selenium's practice form: https://www.selenium.dev/selenium/web/web-form.html"""

    TEXT_BOX = (By.ID, "my-text-id")
    PASSWORD = (By.NAME, "my-password")
    TEXT_AREA = (By.NAME, "my-textarea")
    RADIO_1 = (By.ID, "my-radio-1")
    RADIO_2 = (By.ID, "my-radio-2")
    CHECKBOX_2 = (By.ID, "my-check-2")
    DROPDOWN = (By.NAME, "my-select")
    DATE_PICKER = (By.NAME, "my-date")
    FILE_INPUT = (By.NAME, "my-file")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, ".btn-outline-primary")

    def load(self):
        self.open(WEB_FORM_URL)

    # ---------------- Text inputs ----------------

    def enter_text(self, text):
        self.send_keys(self.TEXT_BOX, text)

    def clear_text(self):
        self.clear(self.TEXT_BOX)

    def get_text_value(self):
        return self.get_value(self.TEXT_BOX)

    def enter_password(self, password):
        self.send_keys(self.PASSWORD, password)

    def get_password_value(self):
        return self.get_value(self.PASSWORD)

    def enter_text_area(self, text):
        self.send_keys(self.TEXT_AREA, text)

    def get_text_area_value(self):
        return self.get_value(self.TEXT_AREA)

    # ---------------- Radio buttons & checkbox ----------------

    def select_radio_1(self):
        self.click(self.RADIO_1)

    def select_radio_2(self):
        self.click(self.RADIO_2)

    def is_radio_1_selected(self):
        return self.is_selected(self.RADIO_1)

    def is_radio_2_selected(self):
        return self.is_selected(self.RADIO_2)

    def check_checkbox(self):
        if not self.is_selected(self.CHECKBOX_2):
            self.click(self.CHECKBOX_2)

    def is_checkbox_checked(self):
        return self.is_selected(self.CHECKBOX_2)

    # ---------------- Dropdown ----------------

    def _dropdown(self):
        return Select(self.get_element(self.DROPDOWN))

    def select_by_text(self, text):
        self._dropdown().select_by_visible_text(text)

    def select_by_value(self, value):
        self._dropdown().select_by_value(value)

    def select_by_index(self, index):
        self._dropdown().select_by_index(index)

    def get_selected_text(self):
        return self._dropdown().first_selected_option.text

    def get_selected_value(self):
        return self._dropdown().first_selected_option.get_attribute("value")

    # ---------------- Date, file, submit ----------------

    def enter_date(self, date):
        self.send_keys(self.DATE_PICKER, date)

    def get_date_value(self):
        return self.get_value(self.DATE_PICKER)

    def upload_file(self, file_path):
        self.send_keys(self.FILE_INPUT, file_path)

    def get_uploaded_file_value(self):
        return self.get_value(self.FILE_INPUT)

    def is_submit_visible(self):
        return self.is_displayed(self.SUBMIT_BUTTON)

    def is_submit_enabled(self):
        return self.is_enabled(self.SUBMIT_BUTTON)

    def submit(self):
        self.click(self.SUBMIT_BUTTON)

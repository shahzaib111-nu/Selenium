import os

# ---------------- Paths ----------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DATA_DIR = os.path.join(PROJECT_ROOT, "test_data")
REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")

# ---------------- URLs ----------------
BASE_URL = "https://www.saucedemo.com/"
WEB_FORM_URL = "https://www.selenium.dev/selenium/web/web-form.html"

# ---------------- Browser ----------------
DEFAULT_BROWSER = "firefox"
FIREFOX_BINARY = "/snap/firefox/current/usr/lib/firefox/firefox"
EXPLICIT_WAIT = 10  # seconds BasePage waits for an element

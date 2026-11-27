import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import DEFAULT_BROWSER, FIREFOX_BINARY
from utils.helpers import load_json
from utils.logger import logger


# ---------------- Command-line option ----------------
# Choose the browser when running:  pytest --browser chrome

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=DEFAULT_BROWSER,
        choices=["firefox", "chrome"],
        help="Browser to run the tests in",
    )


@pytest.fixture
def browser_name(request):
    return request.config.getoption("--browser")


# ---------------- Shared driver ----------------

@pytest.fixture
def driver(browser_name):
    """A fresh browser for each test, closed afterwards.

    Any test can use it by adding `driver` as a parameter.
    """
    logger.info(f"Starting {browser_name}")

    if browser_name == "chrome":
        driver = webdriver.Chrome(options=ChromeOptions())
    else:
        options = FirefoxOptions()
        options.binary_location = FIREFOX_BINARY
        driver = webdriver.Firefox(options=options)

    yield driver

    driver.quit()
    logger.info(f"Closed {browser_name}")


# ---------------- Logged-in start point ----------------

@pytest.fixture
def inventory_page(driver):
    """Logs in as the valid user and returns the products page.

    Use this in tests that need to start after login (inventory, cart...).
    """
    user = load_json("users.json")["valid_user"]

    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    return InventoryPage(driver)

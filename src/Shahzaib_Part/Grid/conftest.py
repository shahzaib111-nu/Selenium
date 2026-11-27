import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options

GRID_URL = "http://localhost:4444"


@pytest.fixture
def driver():
    options = Options()
    # Snap Firefox: tell the Grid node where the real Firefox binary is
    options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )

    yield driver

    driver.quit()


# ---------------- Chrome on the Windows 11 Grid node ----------------

WINDOWS_GRID_URL = "http://192.168.1.19:4444"


@pytest.fixture
def chrome_driver():
    options = ChromeOptions()
    options.set_capability("platformName", "Windows 11")

    driver = webdriver.Remote(
        command_executor=WINDOWS_GRID_URL,
        options=options
    )

    yield driver

    driver.quit()

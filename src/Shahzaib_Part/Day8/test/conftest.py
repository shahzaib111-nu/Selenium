import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

FIREFOX_BINARY = "/snap/firefox/current/usr/lib/firefox/firefox"


@pytest.fixture
def driver():
    """Shared Firefox driver: a fresh browser for each test, closed afterwards.

    Any test in this folder can use it by adding `driver` as a parameter.
    """
    options = Options()
    options.binary_location = FIREFOX_BINARY

    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()

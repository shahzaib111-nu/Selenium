
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    if request.param == "chrome":
        options = ChromeOptions()

    elif request.param == "firefox":
        options = FirefoxOptions()

    elif request.param == "edge":
        options = EdgeOptions()

    driver = webdriver.Remote(
        command_executor="http://localhost:4444",
        options=options
    )

    yield driver

    driver.quit()


def test_google(driver):

    driver.get("https://www.google.com")

    assert "Google" in driver.title

    print("Browser Test Passed:", driver.capabilities["browserName"])

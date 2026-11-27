from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_windows_chrome():

    options = Options()
    options.set_capability("platformName", "Windows 11")

    driver = webdriver.Remote(
        command_executor="http://192.168.1.19:4444",
        options=options
    )

    try:
        driver.get("https://www.google.com")

        print("Browser:", driver.capabilities["browserName"])
        print("Platform:", driver.capabilities["platformName"])

        assert "Google" in driver.title

    finally:
        driver.quit()
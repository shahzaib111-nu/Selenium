import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By


@pytest.fixture(params=["firefox", "chrome"])
def cross_browser_driver(request):

    browser = request.param

    if browser == "firefox":
        options = FirefoxOptions()
        options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"
        driver = webdriver.Firefox(options=options)

    elif browser == "chrome":
        options = ChromeOptions()
        # Chrome crashes on this GNOME/Wayland desktop (missing 'antialiasing'
        # GNOME setting). Running it through X11 avoids that crash.
        #options.add_argument("--ozone-platform=x11")
        driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


def test_homepage(cross_browser_driver):
    cross_browser_driver.get("https://www.saucedemo.com/")

    assert "Swag Labs" in cross_browser_driver.title


def test_login(cross_browser_driver):
    cross_browser_driver.get("https://www.saucedemo.com/")

    cross_browser_driver.find_element(By.ID, "user-name").send_keys("standard_user")
    cross_browser_driver.find_element(By.ID, "password").send_keys("secret_sauce")
    cross_browser_driver.find_element(By.ID, "login-button").click()

    assert "inventory" in cross_browser_driver.current_url


def test_product_page(cross_browser_driver):
    cross_browser_driver.get("https://www.saucedemo.com/")

    cross_browser_driver.find_element(By.ID, "user-name").send_keys("standard_user")
    cross_browser_driver.find_element(By.ID, "password").send_keys("secret_sauce")
    cross_browser_driver.find_element(By.ID, "login-button").click()

    assert cross_browser_driver.find_element(
        By.CLASS_NAME, "inventory_list"
    ).is_displayed()
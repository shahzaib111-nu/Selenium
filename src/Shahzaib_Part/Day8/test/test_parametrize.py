import pytest
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("username,password,expected", [
    ("standard_user", "secret_sauce", True),
    ("wrong_user", "wrong_password", False),
    ("locked_out_user", "secret_sauce", False)
])
def test_login(driver, username, password, expected):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()

    if expected:
        assert "inventory" in driver.current_url
    else:
        error = driver.find_element(
            By.CLASS_NAME, "error-message-container"
        )
        assert error.is_displayed()


@pytest.mark.parametrize("name,email,age", [
    ("Ali", "ali@gmail.com", 20),
    ("Ahmed", "ahmed@gmail.com", 22),
    ("Sara", "sara@gmail.com", 19)
])
def test_registration_data(name, email, age):
    assert name != ""
    assert "@" in email
    assert age >= 18
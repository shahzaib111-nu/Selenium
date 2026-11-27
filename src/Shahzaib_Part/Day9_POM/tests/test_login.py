import pytest

from pages.login_page import LoginPage
from utils.helpers import load_json
from utils.logger import logger

USERS = load_json("users.json")


@pytest.mark.smoke
def test_login_page_title(driver):
    login_page = LoginPage(driver)
    login_page.load()

    assert "Swag Labs" in login_page.get_title()


@pytest.mark.smoke
@pytest.mark.login
def test_valid_login(driver):

    logger.info("Starting valid login test")

    user = USERS["valid_user"]

    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    assert "inventory" in login_page.get_url()

    logger.info("Login test passed")


# Data-driven: runs once for each user in test_data/users.json -> "invalid_users"
@pytest.mark.login
@pytest.mark.regression
@pytest.mark.parametrize(
    "user", USERS["invalid_users"], ids=[u["case"] for u in USERS["invalid_users"]]
)
def test_invalid_login(driver, user):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    assert login_page.is_error_displayed(), "Error message was not shown"
    logger.info(f"{user['case']}: {login_page.get_error_message()}")

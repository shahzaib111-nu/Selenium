
import pytest


# ---------------- Test Order ----------------

@pytest.mark.order(1)
def test_login():
    print("Login successful")
    assert True


@pytest.mark.order(2)
def test_add_product():
    print("Product added")
    assert True


@pytest.mark.order(3)
def test_checkout():
    print("Checkout completed")
    assert True


# ---------------- Dependencies ----------------

@pytest.mark.order(4)
@pytest.mark.dependency()
def test_user_authentication():
    assert True


@pytest.mark.order(5)
@pytest.mark.dependency(depends=["test_user_authentication"])
def test_profile():
    assert True


@pytest.mark.order(6)
@pytest.mark.dependency(depends=["test_user_authentication", "test_profile"])
def test_user_dashboard():
    assert True


# ---------------- Disabled Test ----------------

@pytest.mark.skip(reason="Feature is under development")
def test_new_feature():
    assert True


# ---------------- Conditional Skip ----------------

browser = "chrome"


@pytest.mark.skipif(browser != "firefox", reason="Firefox only test")
def test_firefox_feature():
    assert True


# ---------------- Expected Failure ----------------

@pytest.mark.xfail(reason="Known bug in application")
def test_known_bug():
    assert 1 == 2

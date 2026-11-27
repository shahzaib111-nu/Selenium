"""Examples of controlling HOW tests run (no browser needed)."""
import pytest


# ---------------- Order + Dependencies ----------------
# pytest-order runs these in the given order.
# pytest-dependency skips a test if a test it depends on failed.

@pytest.mark.order(1)
@pytest.mark.dependency()
def test_user_authentication():
    assert True


@pytest.mark.order(2)
@pytest.mark.dependency(depends=["test_user_authentication"])
def test_profile():
    assert True


@pytest.mark.order(3)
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

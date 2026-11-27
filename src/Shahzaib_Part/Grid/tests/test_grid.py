def test_google(driver):

    driver.get("https://www.google.com")

    assert "Google" in driver.title

    print("Grid Test Passed!")

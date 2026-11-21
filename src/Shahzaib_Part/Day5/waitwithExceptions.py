

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException
)

options = Options()

options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"

driver = webdriver.Firefox(options=options)

try:
    # Part 1: Open website
    driver.get(
        "https://the-internet.herokuapp.com/dynamic_loading/1"
    )

    wait = WebDriverWait(driver, 10)

    # Part 2: Wait for Start button
    start_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "#start button")
        )
    )

    start_button.click()

    print("Start button clicked!")

    # Part 3: Wait until loading disappears
    wait.until(
        EC.invisibility_of_element_located(
            (By.ID, "loading")
        )
    )

    print("Loading completed!")

    # Part 4: Wait for Hello World
    result = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#finish h4")
        )
    )

    # Part 5: Verify result
    text = result.text

    print("Displayed text:", text)

    assert text == "Hello World!"

    print("Test Passed!")

    # Part 6: Screenshot
    driver.save_screenshot("day5_result.png")

    print("Screenshot saved!")

    # Part 7: Refresh and repeat
    driver.refresh()

    print("Page refreshed!")

    start_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "#start button")
        )
    )

    start_button.click()

    wait.until(
        EC.invisibility_of_element_located(
            (By.ID, "loading")
        )
    )

    result = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#finish h4")
        )
    )

    assert result.text == "Hello World!"

    print("Test passed again after refresh!")

except TimeoutException:
    print("ERROR: Required condition was not satisfied in time!")

except NoSuchElementException:
    print("ERROR: Element could not be located!")

except StaleElementReferenceException:
    print("ERROR: Element reference became stale!")

finally:
    driver.quit()
    print("Browser closed!")

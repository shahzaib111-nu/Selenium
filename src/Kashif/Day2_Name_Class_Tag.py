
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # Find textbox using Name
    text_box = driver.find_element(By.NAME, "my-text")
    text_box.send_keys("Selenium Name Locator")

    # Find submit button using Class Name
    button = driver.find_element(By.CLASS_NAME, "btn")
    print("Button text:", button.text)

    # Find heading using Tag Name
    heading = driver.find_element(By.TAG_NAME, "h1")
    print("Heading:", heading.text)

    input("Press Enter to close...")

finally:
    driver.quit()

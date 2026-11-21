
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

textbox = driver.find_element(By.NAME, "my-text")
textbox.send_keys("Team 5")

checkbox = driver.find_element(By.ID, "my-check-2")
checkbox.click()
print("Checkbox:", checkbox.is_selected())

radio = driver.find_element(By.ID, "my-radio-1")
radio.click()
print("Radio:", radio.is_selected())

input("Press Enter to close...")
driver.quit()

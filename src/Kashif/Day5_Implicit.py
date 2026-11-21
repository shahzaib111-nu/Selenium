
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

textbox = driver.find_element(By.ID, "my-text-id")
textbox.send_keys("Implicit Wait")

print("Text entered")
driver.quit()

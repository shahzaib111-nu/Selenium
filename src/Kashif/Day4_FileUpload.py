
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path

file = Path("test.txt").resolve()
file.write_text("Team 5 Selenium Test")

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

upload = driver.find_element(By.NAME, "my-file")
upload.send_keys(str(file))

print("Selected file:", upload.get_attribute("value"))

input("Press Enter...")
driver.quit()

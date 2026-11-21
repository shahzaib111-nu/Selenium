
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

date_box = driver.find_element(By.NAME, "my-date")
date_box.click()

date_box.send_keys("11/21/2026")
date_box.send_keys(Keys.TAB)

print("Date:", date_box.get_attribute("value"))

input("Press Enter...")
driver.quit()

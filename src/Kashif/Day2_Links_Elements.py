from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

link = driver.find_element(By.LINK_TEXT, "Return to index")
print(link.text)
input("Press Enter to close...")
driver.quit()
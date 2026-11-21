
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

first_input = driver.find_element(By.TAG_NAME, "input")
print("First input:", first_input.get_attribute("type"))

all_inputs = driver.find_elements(By.TAG_NAME, "input")
print("Total inputs:", len(all_inputs))

for element in all_inputs:
    print(element.get_attribute("type"))

input("Press Enter to close...")
driver.quit()

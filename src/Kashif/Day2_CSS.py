
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

#textbox = driver.find_element(By.CSS_SELECTOR, "#my-text-id")
textbox = driver.find_element(By.CSS_SELECTOR, "[name='my-text']")

textbox.send_keys("Learning CSS Selectors")

print("Text entered successfully")

input("Press Enter to close...")
driver.quit()

#other CSS selectors:
# 1. By ID: #my-text-id
# 2. By name: [name='my-text']
# 3. By class: .form-control
# 4. By attribute: [type='text']
# 5. By pseudo-class: input:focus
# 6. By combination: input.form-control[name='my-text']
# 7. By partial match: input[name^='my-'] - starts with 'my-'


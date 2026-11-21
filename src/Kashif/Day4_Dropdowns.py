
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

dropdown = Select(driver.find_element(By.NAME, "my-select"))

dropdown.select_by_visible_text("Two")
print("Selected:", dropdown.first_selected_option.text)

dropdown.select_by_value("3")
print("Selected:", dropdown.first_selected_option.text)

dropdown.select_by_index(1)
print("Selected:", dropdown.first_selected_option.text)

input("Press Enter to close...")
driver.quit()

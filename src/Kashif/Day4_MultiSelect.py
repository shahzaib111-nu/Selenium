from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/formPage.html")

dropdown = Select(driver.find_element(By.NAME, "multi"))

print("Multiple:", dropdown.is_multiple)

dropdown.select_by_visible_text("Ham")
print("Selected:", dropdown.first_selected_option.text)

dropdown.select_by_visible_text("Onion gravy")
print("Selected:", dropdown.first_selected_option.text)

# for option in dropdown.all_selected_options:
#     print(option.text)

input("Press Enter to close...")
driver.quit()

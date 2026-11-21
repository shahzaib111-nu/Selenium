
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

textbox = driver.find_element(By.ID, "my-text-id")

textbox.send_keys("Hello")
textbox.clear()
textbox.send_keys("Team 5")

print("Value:", textbox.get_attribute("value"))
print("Name:", textbox.get_attribute("name"))
print("Visible:", textbox.is_displayed())
print("Enabled:", textbox.is_enabled())
print("Color:", textbox.value_of_css_property("color"))

button = driver.find_element(By.CSS_SELECTOR, "button")
print("Button text:", button.text)

input("Press Enter...")
driver.quit()

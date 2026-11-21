
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

driver.find_element(By.NAME, "my-text").send_keys("Team 5")
driver.find_element(By.CSS_SELECTOR, "button").click()

wait = WebDriverWait(driver, 10)

message = wait.until(
    EC.visibility_of_element_located((By.ID, "message"))
)

assert message.text == "Received!"
print("TEST PASSED")

driver.quit()

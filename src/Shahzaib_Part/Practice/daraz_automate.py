from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


driver = webdriver.Chrome()
driver.get("https://www.daraz.pk/")

driver.maximize_window()
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("laptop")
search_button = driver.find_element(By.CLASS_NAME, "search-box__button--1oH7")
search_button.click()
wait = WebDriverWait(driver, 10)

laptop = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//*[@id=\"root\"]/div/div[2]/div[1]/div/div[1]/div[2]/div[1]/div/div/div[2]/div[2]/a")
    )
);

laptop.click();
cart_button = driver.find_element(By.XPATH, "//div[@id='module_add_to_cart']//button[2]")
cart_button.click()

input("Press Enter to close the browser...")

driver.quit()
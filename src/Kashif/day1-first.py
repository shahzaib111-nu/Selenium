
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    driver.get("https://www.google.com")
    print("First URL:", driver.current_url)

    time.sleep(3)
    driver.get("https://www.selenium.dev")
    print("Title:", driver.title)

    driver.back()
    print("After Back:", driver.current_url)
    time.sleep(3)
    
    driver.forward()
    print("After Forward:", driver.current_url)
    time.sleep(3)
    
    driver.refresh()
    print("Page Refreshed")
    time.sleep(3)

    html = driver.page_source
    print("HTML Length:", len(html))

    input("Press Enter to close...")

finally:
    driver.quit()

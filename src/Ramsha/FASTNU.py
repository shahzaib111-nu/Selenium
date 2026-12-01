# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.action_chains import ActionChains

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://www.nu.edu.pk")
# time.sleep(3)

# driver.execute_script("window.scrollBy(0, 2000);")
# time.sleep(3)

# wait = WebDriverWait(driver, 10)

# # Plays the video
# openYT = wait.until(
#     EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[src='https://www.youtube.com/embed/ofN-g6xc1Vw']"))
# ).click()
# time.sleep(10)

# driver.execute_script("window.scrollTo(0, 0);")
# time.sleep(1)

# # Find the visible 'Students' menu item in the header
# students_menus = driver.find_elements(By.XPATH, "//header//a[normalize-space()='Students']")
# for menu in students_menus:
#     if menu.is_displayed():
#         ActionChains(driver).move_to_element(menu).perform()
#         break

# time.sleep(1)  # Let the dropdown animation finish

# # Click the visible 'Grading' link
# grading_links = driver.find_elements(By.XPATH, "//header//a[normalize-space()='Grading']")
# for link in grading_links:
#     if link.is_displayed():
#         link.click()
#         break

# time.sleep(3)


# driver.quit()






import time
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
    
options = Options()
options.add_argument("--disable-notifications")
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})

driver = webdriver.Chrome(options=options)

###Book Prints####

# driver.get("https://books.toscrape.com/")

# #driver.maximize_window()
# time.sleep(2)

# booksList=driver.find_elements(By.XPATH,'//h3/a')

# print(booksList[0].get_attribute("title"))
# print(booksList[1].get_attribute("title"))
# print(booksList[2].get_attribute("title"))

# driver.quit()


####Wikipedia###
# driver.get("https://www.wikipedia.org/")

# searchbar=driver.find_element(By.XPATH, "//input[@id='searchInput']")

# searchbar.send_keys("Artificial Intelligence", Keys.RETURN)
# time.sleep(5)

# paras=driver.find_elements(By.XPATH, '//p')

# print(paras[1].text)
# print(paras[2].text)
# print(paras[3].text)

# driver.quit()


####saucedemo######
# driver.get("https://www.saucedemo.com/")

# username=driver.find_element(By.ID,"user-name")
# username.send_keys("standard_user")

# password=driver.find_element(By.ID,"password")
# password.send_keys("secret_sauce")
# time.sleep(5)

# loginbutton=driver.find_element(By.ID,"login-button")
# loginbutton.click()

# # dropdown=driver.find_element(By.XPATH,"//span[@class='select_container']")
# # dropdown.click()
# # time.sleep(5)

# # option=driver.find_element(By.CSS_SELECTOR,"#header_container > div.header_secondary_container > div > span > select > option:nth-child(3)")
# # option.click()
# # time.sleep(5)

# ##if we dropdown using select####
# dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
# dropdown.select_by_visible_text("Price (low to high)")

# items=driver.find_elements(By.XPATH,"//div[@class='inventory_item_name ']")
# print(items[0].text)
# print(items[1].text)
# print(items[2].text)

# driver.quit()


###multiple tab thing####
# driver.get("https://the-internet.herokuapp.com/windows")

# print(driver.title)
# time.sleep(3)
# clicklink=driver.find_element(By.CSS_SELECTOR,"#content > div > a")

# clicklink.click()

# driver.switch_to.window(driver.window_handles[1])
# print(driver.title)
# time.sleep(3)

# driver.switch_to.window(driver.window_handles[0])

# driver.quit()


###iframe###
driver.get("https://the-internet.herokuapp.com/iframe")

driver.switch_to.frame(driver.find_element(By.ID,"mce_0_ifr"))

texteditor=driver.find_element(By.ID,"tinymce")
texteditor.clear()
time.sleep(2)

texteditor.send_keys("Welcome to Selenium ")
time.sleep(2)   

print(texteditor.text)

driver.switch_to.default_content()
h3text=driver.find_element(By.TAG_NAME,"h3")
print(h3text.text)

driver.quit()
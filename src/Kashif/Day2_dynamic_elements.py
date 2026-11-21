
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

text_box=driver.find_element(By.XPATH, "//input[starts-with(@id,'my-text')]")
text_box.send_keys("Dyanmic XPath Works!")

input("Press Enter...")
driver.quit()

#Locater Debbugging:
#It means that the XPath expression is not able to locate the element on the web page. This can happen for a variety of reasons, such as:
#1. The element may not exist on the page at the time the XPath is evaluated.
#2. The element may be located in a different part of the page than expected.
#3. The XPath expression may be incorrect or not specific enough to locate the element.
#Solution: 
#1. Check that the element exists on the page and is visible.
#2. Use a more specific XPath expression that uniquely identifies the element.


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

text_box=driver.find_element(By.XPATH, "//input[@id='my-text-id']")
text_box.send_keys("XPath Works!")

input("Press Enter...")
driver.quit()

#Other ways to locate elements using XPath:
# 1. By tag name: //input[@id='my-text-id']
# or By tag name: //input[@name='my-text'] ---exact name match
# 2. By class name: //input[@class='form-control']
# 3. By attribute: //input[@name='my-text']
# 4. By text: //button[text()='Submit']
# 5. By partial text: //button[contains(text(), 'Submit')]

#-----------------------

# 1. By tag name: //input[@id='my-text-id']
# 2. By tag name: //input[@name='my-text'] 
# 3. //input[contains(@id,'text')]
# 4. //input[starts-with(@id,'my-')]
# 5. //input[@type='text']

#absolute xpath: /html/body/div/form/div[1]/input - means the input element is located inside a div, which is inside a form, which is inside the body of the HTML document. This is an absolute path to the element, starting from the root of the document.
#relative xpath: //input[@id='my-text-id'] -means the input element is located anywhere in the document, as long as it has an id attribute with the value "my-text-id". This is a relative path to the element, starting from anywhere in the document.

#--------------------------------Xpath axes

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

textbox = driver.find_element(
    By.XPATH,
    "//input[@id='my-text-id']/parent::div//input[@id='my-text-id']"
)
textbox.send_keys("XPath Axes Working")

input("Press Enter...")
driver.quit()
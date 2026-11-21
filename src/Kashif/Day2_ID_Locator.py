
from selenium import webdriver
from selenium.webdriver.common.by import By # it is used to locate elements on the web page

driver = webdriver.Chrome() # it is used to open the Chrome browser

try: #it is used to handle exceptions and ensure that the browser is closed properly
    driver.get("https://www.selenium.dev/selenium/web/web-form.html") #it is used to navigate to the specified URL

    text_box = driver.find_element(By.ID, "my-text-id")#it is used to locate the text box element on the web page using its ID attribute and store it in the variable text_box which is used to interact with the text box element later in the code

    #we can also use find_name to locate the text box like this ...
    #driver.find_element(By.NAME, "my-text")
    text_box.send_keys("Team 5 Selenium") #this line is used to enter the text "Team 5 Selenium" into the text box element located in the previous line using the send_keys() method which simulates typing into the text box

    print("Text entered successfully")

    input("Press Enter to close...")

finally:
    driver.quit()

#-------------by class name:
#we can also locate elements using their class name. For example, if we have a button with the class name "submit-button", we can locate it like this:
#submit_button = driver.find_element(By.CLASS_NAME, "submit-button")
#only one class name can be used to locate an element. If there are multiple elements with the same class name, it will return the first one it finds.
#-------------by tag name:
#we can also locate elements using their tag name. For example, if we have a button with the tag name "button", we can locate it like this:
#submit_button = driver.find_element(By.TAG_NAME, "button") 

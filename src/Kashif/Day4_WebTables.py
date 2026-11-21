
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/tables")

table = driver.find_element(By.ID, "table1")

rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

print("Total rows:", len(rows))

for row in rows:
    print(row.text)

driver.quit()


#-----
'''cells = rows[0].find_elements(By.TAG_NAME, "td")
print(cells[1].text)'''
#the above code will print the second cell of the first row of the table.

#Pagination:
#It means the process of dividing a large set of data into smaller chunks or pages, allowing users to navigate through the data more easily.
#In web applications, pagination is often used to display a limited number of items per page, with navigation controls to move between pages.
#This helps improve performance and user experience by reducing the amount of data loaded at once and making it easier for users to find specific information.

#how to implement pagination in selenium?
#To implement pagination in Selenium, the code is: 
'''
Pagination code:
# Find the pagination element
pagination = driver.find_element(By.CLASS_NAME, "pagination")
# Find all the page links within the pagination element
page_links = pagination.find_elements(By.TAG_NAME, "a")
# Iterate through each page link and click on it
for page_link in page_links:
    page_link.click()
    # Wait for the page to load (you may need to add explicit waits here)
    # Perform actions on the current page
    # For example, you can scrape data or interact with elements on the current page
    # After finishing actions on the current page, move to the next page
    # You can add a delay or wait for a specific element to appear before proceeding to the next page


'''
"""
Day 4 - Web Tables
Read rows, headers and cells of table1 and look for "Smith".
"""

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By

# ---------------- Setup ----------------
firefox_options = Options()

firefox_options.binary_location = (
    "/snap/firefox/current/usr/lib/firefox/firefox"
)

driver = webdriver.Firefox(options=firefox_options)

try:
    driver.get("https://the-internet.herokuapp.com/tables")
    assert "tables" in driver.current_url, "Tables page did not open"

    # ---------------- Table, rows and headers ----------------
    First_table = driver.find_element(By.ID, "table1")
    assert First_table.is_displayed(), "Table 1 is not visible"

    rows = First_table.find_elements(By.TAG_NAME, "tr")
    print("Number of rows in the first table:", len(rows))
    assert len(rows) > 1, "Table has no data rows"

    headers = First_table.find_elements(By.TAG_NAME, "th")
    print("Number of headers in the first table:", len(headers))
    assert len(headers) > 0, "Table has no headers"

    for header in headers:
        print(header.text)

    # ---------------- Print all cells ----------------
    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        for cell in cells:
            print(cell.text)

    # ---------------- Search for "Smith" ----------------
    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        for cell in cells:
            if cell.text == "Smith":
                print("Found Smith in the first table!")
                break
    assert "Smith" in First_table.text, "Smith not found in the first table"

    input("Press Enter to continue...")
    print(row.text)

finally:
    # ---------------- Teardown ----------------
    driver.quit()

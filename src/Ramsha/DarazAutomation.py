# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# # Set up Chrome options
# options = webdriver.ChromeOptions()
# options.add_argument("--start-maximized")
# # Optional: Reduce basic automation detection flags
# options.add_argument("--disable-blink-features=AutomationControlled")
# options.add_experimental_option("excludeSwitches", ["enable-automation"])

# driver = webdriver.Chrome(options=options)
# wait = WebDriverWait(driver, 15)

# try:
#     # 1. Open Daraz.pk
#     driver.get("https://daraz.pk")

#     # 2. Search for a product
#     search_query = "wireless earbuds"
#     search_box = wait.until(
#         EC.element_to_be_clickable((By.CSS_SELECTOR, "input#q, input[type='search']"))
#     )
#     search_box.clear()
#     search_box.send_keys(search_query)
#     search_box.send_keys(Keys.RETURN)

#     # 3. Wait for search results and click the first product
#     first_product = wait.until(
#         EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-qa-locator='product-item'] a"))
#     )
#     product_url = first_product.get_attribute("href")
#     driver.get(product_url)

#     # 4. Wait for the 'Add to Cart' button on the product page and click it
#     # Matches the button text regardless of minor CSS class changes
#     add_to_cart_btn = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "//button[contains(., 'Add to Cart') or contains(., 'ADD TO CART')]")
#         )
#     )
    
#     # Scroll slightly into view to avoid sticky headers blocking the click
#     driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_to_cart_btn)
#     time.sleep(1)
#     add_to_cart_btn.click()

#     print("Clicked 'Add to Cart' successfully!")
    
#     # Pause briefly so you can see the login modal or cart confirmation
#     time.sleep(5)

# except Exception as e:
#     print(f"An error occurred: {e}")

# finally:
#     driver.quit()


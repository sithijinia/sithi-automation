from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.saucedemo.com")

# 1. Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# 2. Add backpack and open cart
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# 3. Checkout
driver.find_element(By.ID, "checkout").click()      # only on cart page
print("Cart page → Checkout clicked")

# 4. Fill your information
driver.find_element(By.ID, "first-name").send_keys("Sithi")   # only on info page
driver.find_element(By.ID, "last-name").send_keys("Nahar")
driver.find_element(By.ID, "postal-code").send_keys("1207")
driver.find_element(By.ID, "continue").click()

# 5. Overview page
driver.find_element(By.ID, "finish")                # wait: only on overview page
title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
print("Page:", title)
print("Item:", item)
assert title == "Checkout: Overview", "Overview page did not open!"
assert item == "Sauce Labs Backpack", "Wrong item!"
print("Overview PASS ✅")

# 6. Check the price
subtotal = driver.find_element(By.CLASS_NAME, "summary_subtotal_label").text
tax = driver.find_element(By.CLASS_NAME, "summary_tax_label").text
total = driver.find_element(By.CLASS_NAME, "summary_total_label").text
print(subtotal)
print(tax)
print(total)
assert "29.99" in subtotal, "Wrong item price!"
print("Price PASS ✅")

# 7. Finish the order
driver.find_element(By.ID, "finish").click()
message = driver.find_element(By.CLASS_NAME, "complete-header").text   # only on complete page
print("Message:", message)
assert message == "Thank you for your order!", "Order not completed!"
driver.save_screenshot("order_complete.png")
print("Order complete PASS ✅ 📸")

# 8. Back to products
driver.find_element(By.ID, "back-to-products").click()
driver.find_element(By.CLASS_NAME, "inventory_list")                   # only on products page
title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
assert title == "Products", "Did not go back home!"
print("Back home PASS ✅")

driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.saucedemo.com")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# 1. Add the backpack
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
print("Cart count:", badge)
assert badge == "1", "Cart count should be 1!"
print("Add 1 item PASS ✅")

# 2. Button changed to Remove?
button_text = driver.find_element(By.ID, "remove-sauce-labs-backpack").text
print("Button now says:", button_text)
assert button_text == "Remove", "Button did not change!"
print("Button change PASS ✅")

# 3. Add the bike light
driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
print("Cart count:", badge)
assert badge == "2", "Cart count should be 2!"
print("Add 2 items PASS ✅")

# 4. Open the cart and check names
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
driver.find_element(By.ID, "checkout")   # wait: only on the cart page
title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
print("Page:", title)
assert title == "Your Cart", "Cart page did not open!"

items = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
names = []
for item in items:
    names.append(item.text)
print("Items in cart:", names)
assert len(names) == 2, "Cart should have 2 items!"
assert "Sauce Labs Backpack" in names, "Backpack missing!"
assert "Sauce Labs Bike Light" in names, "Bike light missing!"
print("Cart items PASS ✅")

# 5. Remove the backpack
driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
print("Cart count:", badge)
assert badge == "1", "Cart count should be 1!"
print("Remove 1 item PASS ✅")

# 6. Remove the bike light -> badge should disappear
driver.find_element(By.ID, "remove-sauce-labs-bike-light").click()
badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
print("Badges found:", len(badges))
assert len(badges) == 0, "Badge should be gone!"
print("Empty cart PASS ✅")
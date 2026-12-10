import pytest
from selenium.webdriver.common.by import By


@pytest.mark.regression
def test_six_products(logged_in_driver):
    items = logged_in_driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(items) == 6


@pytest.mark.smoke
def test_add_to_cart(logged_in_driver):
    logged_in_driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    badge = logged_in_driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert badge == "1"
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.fixture
def inventory(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)


@pytest.mark.smoke
def test_cart_title(driver, inventory):
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.get_title() == "Your Cart"


@pytest.mark.regression
def test_cart_shows_added_items(driver, inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.add_to_cart("sauce-labs-bike-light")
    inventory.open_cart()
    cart = CartPage(driver)
    names = cart.get_item_names()
    assert cart.get_item_count() == 2
    assert "Sauce Labs Backpack" in names
    assert "Sauce Labs Bike Light" in names


@pytest.mark.regression
def test_remove_in_cart(driver, inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove_item("sauce-labs-backpack")
    assert "Sauce Labs Backpack" not in cart.get_item_names()
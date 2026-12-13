import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def inventory(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)


@pytest.mark.smoke
def test_title_is_products(inventory):
    assert inventory.get_title() == "Products"


@pytest.mark.regression
def test_six_items(inventory):
    assert inventory.get_item_count() == 6


@pytest.mark.smoke
def test_add_two_items(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.add_to_cart("sauce-labs-bike-light")
    assert inventory.get_cart_count() == 2


@pytest.mark.regression
def test_remove_item(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.remove_from_cart("sauce-labs-backpack")
    assert inventory.get_cart_count() == 0
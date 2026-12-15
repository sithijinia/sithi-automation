import os
import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def checkout(driver, inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(driver).go_to_checkout()
    return CheckoutPage(driver)


@pytest.mark.smoke
def test_complete_order(driver, checkout):
    checkout.fill_info("Test", "User", "1207")
    checkout.continue_checkout()
    assert "29.99" in checkout.get_subtotal()
    checkout.finish()
    assert checkout.get_complete_message() == "Thank you for your order!"
    os.makedirs("screenshots", exist_ok=True)
    driver.save_screenshot("screenshots/order_complete.png")


@pytest.mark.regression
@pytest.mark.parametrize("first, last, postal, expected_error", [
    ("", "User", "1207", "First Name is required"),
    ("Test", "", "1207", "Last Name is required"),
    ("Test", "User", "", "Postal Code is required"),
])
def test_checkout_errors(checkout, first, last, postal, expected_error):
    checkout.fill_info(first, last, postal)
    checkout.continue_checkout()
    assert expected_error in checkout.get_error()
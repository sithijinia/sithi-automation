import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_login_pom(driver):
    page = LoginPage(driver)
    page.open()
    page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", [
    ("locked_out_user", "secret_sauce", "locked out"),
    ("wrong_user", "secret_sauce", "do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_login_errors_pom(driver, username, password, expected_error):
    page = LoginPage(driver)
    page.open()
    page.login(username, password)
    assert expected_error in page.get_error()
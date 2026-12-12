import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_login_pom(driver):
    page = LoginPage(driver)
    page.open()
    page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url


@pytest.mark.regression
def test_locked_user_pom(driver):
    page = LoginPage(driver)
    page.open()
    page.login("locked_out_user", "secret_sauce")
    assert "locked out" in page.get_error()
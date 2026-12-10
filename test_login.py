import pytest
from selenium.webdriver.common.by import By


def login(driver, username, password):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


@pytest.mark.smoke
def test_valid_login(driver):
    login(driver, "standard_user", "secret_sauce")
    title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
    assert title == "Products"


@pytest.mark.regression
def test_locked_user(driver):
    login(driver, "locked_out_user", "secret_sauce")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "locked out" in error


@pytest.mark.regression
def test_wrong_password(driver):
    login(driver, "standard_user", "wrong_pass")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "do not match" in error


@pytest.mark.regression
@pytest.mark.parametrize("username", [
    "standard_user",
    "problem_user",
    "performance_glitch_user",
])
def test_valid_users(driver, username):
    login(driver, username, "secret_sauce")
    title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
    assert title == "Products"


@pytest.mark.regression
@pytest.mark.parametrize("username, expected_error", [
    ("locked_out_user", "locked out"),
    ("wrong_user", "do not match"),
    ("", "Username is required"),
])
def test_login_errors(driver, username, expected_error):
    login(driver, username, "secret_sauce")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert expected_error in error
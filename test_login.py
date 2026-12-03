from selenium import webdriver
from selenium.webdriver.common.by import By


def login(driver, username, password):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_valid_login():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    login(driver, "standard_user", "secret_sauce")
    title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
    driver.quit()
    assert title == "Products"


def test_locked_user():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    login(driver, "locked_out_user", "secret_sauce")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    driver.quit()
    assert "locked out" in error


def test_wrong_password():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    login(driver, "standard_user", "wrong_pass")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    driver.quit()
    assert "do not match" in error
from selenium import webdriver
from Page.loginpage import loginPage
import time
import pytest

@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.saucedemo.com")
    yield driver
    driver.quit()
def test_valid_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("standard_user")
    loggedpage.enter_password("secret_sauce")
    loggedpage.click_login()

    assert "inventory" in driver.current_url
def test_pwdvalid_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("standard_user")
    loggedpage.enter_password("secret_")
    loggedpage.click_login()

    assert "Epic sadface" in loggedpage.get_error_message()
def test_uservalid_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("standard_")
    loggedpage.enter_password("secret_sauce")
    loggedpage.click_login()

    assert "Epic sadface" in loggedpage.get_error_message()
def test_blank_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("")
    loggedpage.enter_password("")
    loggedpage.click_login()

    assert "Username is required" in loggedpage.get_error_message()
def test_blank_pwd_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("standard_user")
    loggedpage.enter_password("")
    loggedpage.click_login()

    assert "Password is required" in loggedpage.get_error_message()
def test_blank_user_login(driver):

    loggedpage = loginPage(driver)

    loggedpage.enter_username("")
    loggedpage.enter_password("secret_sauce")
    loggedpage.click_login()

    assert "Username is required" in loggedpage.get_error_message()

    
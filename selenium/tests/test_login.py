import pytest
from selenium import webdriver
from pages.login_page import LoginPage

class TestLogin:

    def test_login_valid(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "secret_sauce")
        assert "inventory" in driver.current_url

    def test_login_wrong_password(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "wrongpassword")
        error = page.get_error_message()
        assert "Username and password do not match" in error

    def test_login_wrong_username(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("wrong_user", "secret_sauce")
        error = page.get_error_message()
        assert "Username and password do not match" in error

    def test_login_empty_fields(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("", "")
        error = page.get_error_message()
        assert "Username is required" in error

    def test_login_locked_user(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("locked_out_user", "secret_sauce")
        error = page.get_error_message()
        assert "locked out" in error
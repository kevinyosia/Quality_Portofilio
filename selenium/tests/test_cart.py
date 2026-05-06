import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.cart_page import CartPage

class TestCart:

    def test_add_to_cart(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")

        cart = CartPage(driver)
        cart.open_inventory()
        cart.add_to_cart()
        assert cart.get_cart_badge() == "1"

    def test_remove_from_cart(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")

        cart = CartPage(driver)
        cart.open_inventory()
        cart.add_to_cart()
        cart.open_cart()
        cart.remove_from_cart()
        assert cart.get_cart_badge() == ""

    def test_checkout_success(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")

        cart = CartPage(driver)
        cart.open_inventory()
        cart.add_to_cart()
        cart.open_cart()
        cart.proceed_checkout("Kevin", "Yosia", "12345")
        assert "Thank you" in cart.get_success_message()
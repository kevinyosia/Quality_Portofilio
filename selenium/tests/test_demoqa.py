import pytest
from selenium import webdriver
from pages.form_page import FormPage
from pages.alert_page import AlertPage
from pages.datepicker_page import DatePickerPage

class TestForm:

    def test_form_submit_valid(self, driver):
        page = FormPage(driver)
        page.open()
        page.fill_form("Kevin", "Yosia", "kevin@test.com", "0812345678")
        page.submit()
        assert "Thanks for submitting the form" in page.get_success_message()

class TestAlert:

    def test_alert_accept(self, driver):
        page = AlertPage(driver)
        page.open()
        text = page.click_alert()
        assert "You clicked a button" in text

    def test_confirm_ok(self, driver):
        page = AlertPage(driver)
        page.open()
        result = page.click_confirm_ok()
        assert "Ok" in result

    def test_confirm_cancel(self, driver):
        page = AlertPage(driver)
        page.open()
        result = page.click_confirm_cancel()
        assert "Cancel" in result

    def test_prompt_input(self, driver):
        page = AlertPage(driver)
        page.open()
        result = page.click_prompt("Kevin QA")
        assert "Kevin QA" in result

class TestDatePicker:

    def test_set_date(self, driver):
        page = DatePickerPage(driver)
        page.open()
        page.set_date("05/15/2025")
        value = page.get_date_value()
        assert "05/15/2025" in value
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class DatePickerPage:
    URL = "https://demoqa.com/date-picker"

    DATE_INPUT      = (By.ID, "datePickerMonthYearInput")
    DATETIME_INPUT  = (By.ID, "dateAndTimePickerInput")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def set_date(self, date_str):
        field = self.driver.find_element(*self.DATE_INPUT)
        field.click()
        field.send_keys(Keys.CONTROL + "a")
        field.send_keys(date_str)
        field.send_keys(Keys.ENTER)

    def get_date_value(self):
        return self.driver.find_element(*self.DATE_INPUT).get_attribute("value")
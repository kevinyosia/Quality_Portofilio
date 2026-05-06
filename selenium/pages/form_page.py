from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class FormPage:
    URL = "https://demoqa.com/automation-practice-form"

    FIRST_NAME     = (By.ID, "firstName")
    LAST_NAME      = (By.ID, "lastName")
    EMAIL          = (By.ID, "userEmail")
    MOBILE         = (By.ID, "userNumber")
    SUBMIT_BTN     = (By.ID, "submit")
    SUCCESS_MODAL  = (By.ID, "example-modal-sizes-title-lg")
    CLOSE_BTN      = (By.ID, "closeLargeModal")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def fill_form(self, firstname, lastname, email, mobile):
        self.driver.find_element(*self.FIRST_NAME).send_keys(firstname)
        self.driver.find_element(*self.LAST_NAME).send_keys(lastname)
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.MOBILE).send_keys(mobile)

    def submit(self):
        self.driver.execute_script(
            "document.getElementById('submit').click();"
        )

    def get_success_message(self):
        return self.driver.find_element(*self.SUCCESS_MODAL).text

    def is_email_invalid(self):
        email = self.driver.find_element(*self.EMAIL)
        return email.get_attribute("class") and "field-error" in email.get_attribute("class")
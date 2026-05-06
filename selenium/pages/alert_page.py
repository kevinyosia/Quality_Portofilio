from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AlertPage:
    URL = "https://demoqa.com/alerts"

    ALERT_BTN         = (By.ID, "alertButton")
    CONFIRM_BTN       = (By.ID, "confirmButton")
    PROMPT_BTN        = (By.ID, "promtButton")
    CONFIRM_RESULT    = (By.ID, "confirmResult")
    PROMPT_RESULT     = (By.ID, "promptResult")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def click_alert(self):
        self.driver.find_element(*self.ALERT_BTN).click()
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.accept()
        return text

    def click_confirm_ok(self):
        self.driver.find_element(*self.CONFIRM_BTN).click()
        self.wait.until(EC.alert_is_present())
        self.driver.switch_to.alert.accept()
        return self.driver.find_element(*self.CONFIRM_RESULT).text

    def click_confirm_cancel(self):
        self.driver.find_element(*self.CONFIRM_BTN).click()
        self.wait.until(EC.alert_is_present())
        self.driver.switch_to.alert.dismiss()
        return self.driver.find_element(*self.CONFIRM_RESULT).text

    def click_prompt(self, text):
        self.driver.find_element(*self.PROMPT_BTN).click()
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert.send_keys(text)
        alert.accept()
        return self.driver.find_element(*self.PROMPT_RESULT).text
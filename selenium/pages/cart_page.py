from selenium.webdriver.common.by import By

class CartPage:
    INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
    CART_URL      = "https://www.saucedemo.com/cart.html"

    ADD_TO_CART_BTN    = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON          = (By.CLASS_NAME, "shopping_cart_link")
    CART_ITEM          = (By.CLASS_NAME, "cart_item")
    REMOVE_BTN         = (By.ID, "remove-sauce-labs-backpack")
    CART_BADGE         = (By.CLASS_NAME, "shopping_cart_badge")
    CHECKOUT_BTN       = (By.ID, "checkout")
    FIRST_NAME_INPUT   = (By.ID, "first-name")
    LAST_NAME_INPUT    = (By.ID, "last-name")
    POSTAL_INPUT       = (By.ID, "postal-code")
    CONTINUE_BTN       = (By.ID, "continue")
    FINISH_BTN         = (By.ID, "finish")
    SUCCESS_MESSAGE    = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def open_inventory(self):
        self.driver.get(self.INVENTORY_URL)

    def add_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BTN).click()

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEM)

    def remove_from_cart(self):
        self.driver.find_element(*self.REMOVE_BTN).click()

    def get_cart_badge(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return badges[0].text if badges else ""

    def proceed_checkout(self, firstname, lastname, postal):
        self.driver.find_element(*self.CHECKOUT_BTN).click()
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(firstname)
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(lastname)
        self.driver.find_element(*self.POSTAL_INPUT).send_keys(postal)
        self.driver.find_element(*self.CONTINUE_BTN).click()
        self.driver.find_element(*self.FINISH_BTN).click()

    def get_success_message(self):
        return self.driver.find_element(*self.SUCCESS_MESSAGE).text
from time import sleep

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class Locators:
    FIRST_NAME = (By.ID, "customer_first_name")

class CreateAccountPage(BasePage):
    """
    Create Account Page Object
    """
    def choose_gender(self, gender):
        pass

    def enter_first_name(self, first_name):
        self.driver.find_element(*Locators.FIRST_NAME).send_keys(first_name)

    def _verify_page(self):
        # TODO: Improve
        sleep(3)

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.create_account_page import CreateAccountPage


class Locators:
    """Home Page elements Locators"""
    EMAIL_INPUT = (By.ID, "email_create")
    REGISTRATION_BUTTON = (By.NAME, "SubmitCreate")

class AuthenticationPage(BasePage):
    """Home Page elements Locators"""

    def enter_new_account_email(self, email):
        """
        Enter email for new user registration
        """
        self.driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        pass

    def click_create_account_button(self):
        self.driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        return CreateAccountPage(self.driver)
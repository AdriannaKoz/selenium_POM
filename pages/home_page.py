from selenium.webdriver.common.by import By

from pages.authentication_page import AuthenticationPage
from pages.base_page import BasePage

class Locators:
    """Home Page elements Locators"""
    SIGN_IN_LINK = (By.CLASS_NAME, "login") #krotka, wielkimi literami zapisywane s stale

class HomePage(BasePage):
    """"
    Home page object
    """
    def click_sign_in(self):
        """"
        click sign in link and goes to Authentication Page
        """
        el = self.driver.find_element(*Locators.SIGN_IN_LINK).click() #gwiazdka to rozpakowanie krotki, argsy
        return AuthenticationPage(self.driver)
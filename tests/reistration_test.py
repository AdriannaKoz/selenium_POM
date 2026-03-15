import email
from time import sleep

from pages.authentication_page import AuthenticationPage
from tests.base_test import BaseTest

class ReistrationTest(BaseTest):
    def setUp(self):
        super().setUp() #super to wywoywanie setUpa z klasy nadrzednej -> tutaj (BaseTest)
        self.authentication_page = self.home_page.click_sign_in()
        self.enter_new_account_email = self.authentication_page.enter_new_account_email("email@email.email")
        self.create_account_page = self.authentication_page.click_create_account_button()



    def testNoSurname(self):
        self.create_account_page.enter_first_name()
        sleep(3)

import unittest
from  selenium import webdriver
from selenium.webdriver import Chrome
from pages.home_page import HomePage

class BaseTest(unittest.TestCase):
    """
    Base Test object for each Test Case
    """
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost:8080")
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()
        self.home_page = HomePage(self.driver)

    def tearDown(self):
        self.driver.quit()


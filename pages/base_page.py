from utils.seleniumwrapper import SeleniumWrapper
from pages.navigation_page import NavigationPage

class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.sel = SeleniumWrapper(driver)
        self.nav = NavigationPage(driver)
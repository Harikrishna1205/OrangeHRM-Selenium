from objectrepository.navigation_locators import NavigationLocators
from utils.seleniumwrapper import SeleniumWrapper           

nav_loc = NavigationLocators()

class NavigationPage:
    def __init__(self,driver):
        self.driver = driver
        self.sel = SeleniumWrapper(driver)
        
    def get_modules(self):
        return self.driver.find_elements(*nav_loc.modules)

    def navigate_to_admin_module(self):
        self.sel.click_on_element(nav_loc.admin_module)

    def navigate_to_pim_module(self):
        self.sel.click_on_element(nav_loc.pim_module)

    def navigate_to_leave_module(self):
        self.sel.click_on_element(nav_loc.leave_module)

    def navigate_to_time_module(self):
        self.sel.click_on_element(nav_loc.time_module)

    def navigate_to_recruitment_module(self):
        self.sel.click_on_element(nav_loc.recruitment_module)

    def navigate_to_my_info_module(self):
        self.sel.click_on_element(nav_loc.my_info_module)

    def navigate_to_performance_module(self):
        self.sel.click_on_element(nav_loc.performance_module)

    def navigate_to_dashboard_module(self):
        self.sel.click_on_element(nav_loc.dashboard_module)
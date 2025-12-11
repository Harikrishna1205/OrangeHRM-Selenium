
# class DashboardPage:
#     def __init__(self,driver):
#         self.driver = driver
#         self.time_to_work = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Time at Work"]')
#         self.my_actions = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="My Actions"]')
#         self.quick_launch = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Quick Launch"]')
#         self.buzz_latest_posts = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Buzz Latest Posts"]') 
#         self.employees_on_leave = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Employees on Leave Today"]') 
#         self.employee_distribution =('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text()="Employee Distribution by Sub Unit"]')
#         self.employee_distribution_by_location = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text()="Employee Distribution by Location"]')

#     def is_time_to_work_displayed(self):
#         return self.driver.find_element(*self.time_to_work).is_displayed()
    
#     def is_my_actions_displayed(self):
#         return self.driver.find_element(*self.my_actions).is_displayed()
    
#     def is_quick_launch_displayed(self):
#         return self.driver.find_element(*self.quick_launch).is_displayed()
    
#     def is_buzz_latest_posts_displayed(self):
#         return self.driver.find_element(*self.buzz_latest_posts).is_displayed()
    
#     def is_employees_on_leave_displayed(self):
#         return self.driver.find_element(*self.employees_on_leave).is_displayed()
    
#     def is_employee_distribution_displayed(self):
#         return self.driver.find_element(*self.employee_distribution).is_displayed()
    
#     def is_employee_distribution_by_location_displayed(self):
#         return self.driver.find_element(*self.employee_distribution_by_location).is_displayed()


from objectrepository.dashboard_locators import DashboardLocators
from pages.base_page import BasePage
# from utils.seleniumwrapper import SeleniumWrapper

dash_loc = DashboardLocators()

class DashboardPage(BasePage):


    #we are inheriting BasePage so no need to define init again

    # def __init__(self,driver):                              
    #     self.driver = driver
    #     self.sel = SeleniumWrapper(driver)  

    def is_time_to_work_displayed(self):
        # return self.driver.find_element(*dash_loc.time_to_work).is_displayed()
        return self.sel.is_displayed_on_dashboard(dash_loc.time_to_work)
    
    def is_my_actions_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.my_actions)

    def is_quick_launch_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.quick_launch)

    def is_buzz_latest_posts_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.buzz_latest_posts)
    
    def is_employees_on_leave_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.employees_on_leave)
    
    def is_employee_distribution_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.employee_distribution)

    def is_employee_distribution_by_location_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.employee_distribution_by_location)
    
    def is_upgrade_button_displayed(self):
        return self.sel.is_displayed_on_dashboard(dash_loc.upgrade_button)
    
    def click_profile_dropdown(self):
        self.sel.click_on_element(dash_loc.profile_dropdown)

    def click_logout(self):
        self.sel.click_on_element(dash_loc.logout)


    
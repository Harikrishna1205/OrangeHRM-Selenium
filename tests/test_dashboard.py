# import pytest
# import time
# from pages.login_page import LoginPage
# from pages.dashboard_page import DashboardPage



# def test_valid_login(driver):
#     log = LoginPage(driver) 
#     log.login("Admin","admin123")
#     time.sleep(3) 

#     assert "dashboard" in driver.current_url
#     print("Valid login test passed")


# class TestDashboardWidgets:
  
#     def test_time_to_work_displayed(self,driver):
#         dash = DashboardPage(driver)
#         time.sleep(2)
#         assert dash.is_time_to_work_displayed()
#         print("Time to Work section is displayed on the dashboard")

#     def test_my_actions_displayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_my_actions_displayed()
#         print("My Actions section is displayed on the dashboard")

#     def test_quick_launch_diplayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_quick_launch_displayed()
#         print("Quick Launch section is displayed on the dashboard")

#     def test_buzz_latest_posts_displayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_buzz_latest_posts_displayed()
#         print("Buzz Latest Posts section is displayed on the dashboard")

#     def test_employees_on_leave_displayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_employees_on_leave_displayed()
#         print("Employees on Leave Today section is displayed on the dashboard")

#     def test_employee_distribution_displayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_employee_distribution_displayed()
#         print("Employee Distribution by Sub Unit section is displayed on the dashboard")

#     def test_employee_distribution_by_location_displayed(self,driver):
#         dash = DashboardPage(driver)
#         assert dash.is_employee_distribution_by_location_displayed()
#         print("Employee Distribution by Location section is displayed on the dashboard")

# class TestLogout:
#     def test_logout(self,driver):
#         dash = DashboardPage(driver)
#         dash.click_profile_dropdown()
#         dash.click_logout()
#         print("Logout successful")



import pytest
import time
from pages.dashboard_page import DashboardPage


# @pytest.mark.usefixtures("valid_login")
class TestDashboardWidgets():
  
    def test_time_to_work_displayed(self,valid_login):  # using valid_login fixture to ensure user is logged in
        dash = DashboardPage(valid_login)
        time.sleep(2)
        assert dash.is_time_to_work_displayed()
        print("Time to Work section is displayed on the dashboard")

    def test_my_actions_displayed(self,driver):   #using driver fixture here because valid_login fixture already helps in login so need not to login again
        dash = DashboardPage(driver)
        assert dash.is_my_actions_displayed()
        print("My Actions section is displayed on the dashboard")

    def test_quick_launch_diplayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_quick_launch_displayed()
        print("Quick Launch section is displayed on the dashboard")

    def test_buzz_latest_posts_displayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_buzz_latest_posts_displayed()
        print("Buzz Latest Posts section is displayed on the dashboard")

    def test_employees_on_leave_displayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_employees_on_leave_displayed()
        print("Employees on Leave Today section is displayed on the dashboard")

    def test_employee_distribution_displayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_employee_distribution_displayed()
        print("Employee Distribution by Sub Unit section is displayed on the dashboard")

    def test_employee_distribution_by_location_displayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_employee_distribution_by_location_displayed()
        print("Employee Distribution by Location section is displayed on the dashboard")

    def test_upgrade_button_displayed(self,driver):
        dash = DashboardPage(driver)
        assert dash.is_upgrade_button_displayed()
        print("Upgrade button is displayed on the dashboard")
  
class TestLogout:
    def test_logout(self,driver):
        dash = DashboardPage(driver)
        dash.click_profile_dropdown()
        dash.click_logout()
        print("Logout successful")





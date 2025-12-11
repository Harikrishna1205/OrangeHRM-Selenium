import time
from pages.navigation_page import NavigationPage

class TestNavigation:

    def test_get_modules(self, valid_login):
        nav = NavigationPage(valid_login)
        time.sleep(2)
        modules = nav.get_modules()
        module_names = [module.text for module in modules]
        print("Modules in the navigation bar:", module_names)
        expected_modules = ['Admin', 'PIM', 'Leave', 'Time', 'Recruitment', 'My Info', 'Performance', 'Dashboard', 'Directory', 'Maintenance', 'Claim', 'Buzz']
        assert module_names == expected_modules
        print("All modules are present in the navigation bar")

    def test_navigate_to_admin(self,driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_admin_module()
        assert "admin" in driver.current_url
        print("Navigation to Admin module successful")

    def test_navigate_to_pim(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_pim_module()
        assert "pim" in driver.current_url
        print("Navigation to PIM module successful")

    def test_navigate_to_leave(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_leave_module()
        assert "leave" in driver.current_url
        print("Navigation to Leave module successful")

    def test_navigate_to_time(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_time_module()
        assert "time" in driver.current_url
        print("Navigation to Time module successful")

    def test_navigate_to_recruitment(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_recruitment_module()
        assert "recruitment" in driver.current_url
        print("Navigation to Recruitment module successful")

    def test_navigate_to_my_info(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_my_info_module()
        assert "pim" in driver.current_url
        print("Navigation to My Info module successful")

    def test_navigate_to_performance(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_performance_module()
        assert "performance" in driver.current_url
        print("Navigation to Performance module successful")

    def test_navigate_to_dashboard(self, driver):
        nav = NavigationPage(driver)
        time.sleep(2)
        nav.navigate_to_dashboard_module()
        assert "dashboard" in driver.current_url
        print("Navigation to Dashboard module successful")
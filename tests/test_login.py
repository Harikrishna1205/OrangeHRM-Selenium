import pytest
import time
from pages.login_page import LoginPage


class TestLoginPage:
    
    def test_valid_login(self,driver):
        log = LoginPage(driver) 
        log.login("Admin","admin123")
        time.sleep(3) 

        assert "dashboard" in driver.current_url
        print("Valid login test passed")  


    def test_invalid_login(self,driver): 
        log = LoginPage(driver)  
        log.login("invalid_user","invalid_pass")
        time.sleep(2)
        
        assert log.get_error_msg().is_displayed()
        print("Invalid login test passed")


    def test_blank(self,driver):
        log =LoginPage(driver)
        log.login("","")

        assert log.get_error_required().is_displayed()
        print("Required fields are blank")
        time.sleep(2)

        

    
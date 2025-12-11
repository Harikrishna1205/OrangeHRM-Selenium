# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from objectrepository.login_locators import LoginLocators

# loc = LoginLocators()

# class LoginPage:

#     def __init__(self,driver):
#         self.driver = driver
#         # self.username_field =('xpath','//input[@placeholder="Username"]')
#         # self.password_field =('xpath','//input[@placeholder="Password"]')
#         # self.login_btn = ('xpath','//button[@type="submit"]')
#         # self.error_msg = ('xpath','//div[@role="alert"]/descendant::p[text() ="Invalid credentials"]')
        
        
#     def enter_username(self,username):
#         WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(loc.username_field)).clear()
#         self.driver.find_element(*loc.username_field).send_keys(username)

#     def enter_password(self,password):
#         WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(loc.password_field)).clear()
#         self.driver.find_element(*loc.password_field).send_keys(password)

#     def click_login(self):
#         WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(loc.login_btn)).click()

#     def login(self,username,password):
#         self.enter_username(username)
#         self.enter_password(password)
#         self.click_login()

#     def get_error_msg(self):
#         return self.driver.find_element(*loc.error_msg)
#     def get_error_required(self):
#         return self.driver.find_element(*loc.error_required)
    
    
        
from objectrepository.login_locators import LoginLocators
from utils.seleniumwrapper import SeleniumWrapper

loc = LoginLocators()

class LoginPage:
    
    def __init__(self,driver):
        self.driver = driver
        self.sel = SeleniumWrapper(driver)
        
    def enter_username(self,username):
        self.sel.wait_for_element(loc.username_field,"visible",10)
        self.sel.enter_text(loc.username_field,username)

    def enter_password(self,password):
        self.sel.wait_for_element(loc.password_field,"visible",10)
        self.sel.enter_text(loc.password_field,password)

    def click_login(self):
        self.sel.wait_for_element(loc.login_btn,"clickable",10)

    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_msg(self):
        return self.driver.find_element(*loc.error_msg)
    def get_error_required(self):
        return self.driver.find_element(*loc.error_required)
    

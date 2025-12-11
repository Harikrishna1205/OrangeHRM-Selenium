from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SeleniumWrapper:
    def __init__(self,driver):
        self.driver = driver

    def click_on_element(self,logical_name):
        self.driver.find_element(*logical_name).click()

    def enter_text(self,logical_name,text):
        self.driver.find_element(*logical_name).send_keys(text)

    def wait_for_element(self,logical_name,condition,timeout=10):
        wait = WebDriverWait(self.driver,timeout)
        if condition == "visible":
            wait.until(EC.visibility_of_element_located(logical_name)).clear()
        elif condition == "clickable":
            wait.until(EC.element_to_be_clickable(logical_name)).click()


    def is_displayed_on_dashboard(self,logical_name):
        return self.driver.find_element(*logical_name).is_displayed()



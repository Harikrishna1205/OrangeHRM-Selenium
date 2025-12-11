import pytest
from selenium import webdriver
from pages.login_page import LoginPage

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)


@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome(options=opts)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()
    yield driver
    driver.quit()
    
@pytest.fixture()
def valid_login(driver):
    from pages.login_page import LoginPage
    log = LoginPage(driver)
    log.login("Admin","admin123")
    return driver


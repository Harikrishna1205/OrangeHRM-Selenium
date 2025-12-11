class LoginLocators:

    def __init__(self):
        self.username_field =('xpath','//input[@placeholder="Username"]')
        self.password_field =('xpath','//input[@placeholder="Password"]')
        self.login_btn = ('xpath','//button[@type="submit"]')
        self.error_msg = ('xpath','//div[@role="alert"]/descendant::p[text() ="Invalid credentials"]')
        self.error_required = ('xpath','//span[text() ="Required"]')
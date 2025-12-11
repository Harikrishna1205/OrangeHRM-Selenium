class DashboardLocators:
    def __init__(self):

        self.time_to_work = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Time at Work"]')
        self.my_actions = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="My Actions"]')
        self.quick_launch = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Quick Launch"]')
        self.buzz_latest_posts = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Buzz Latest Posts"]') 
        self.employees_on_leave = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text() ="Employees on Leave Today"]') 
        self.employee_distribution =('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text()="Employee Distribution by Sub Unit"]')
        self.employee_distribution_by_location = ('xpath','//div[@class="orangehrm-dashboard-widget-header"]/descendant::p[text()="Employee Distribution by Location"]')
        self.upgrade_button  = ('xpath','//button[text() =" Upgrade"]')
        self.profile_dropdown = ('xpath','//span[@class="oxd-userdropdown-tab"]/child::img[@alt="profile picture"]')
        self.logout = ('xpath','//a[text()="Logout"]')
        
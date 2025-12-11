class NavigationLocators:
    def __init__(self):
        self.modules = ('xpath','//li[@class="oxd-main-menu-item-wrapper"]')
        self.search_input = ('xpath', '//input[@placeholder="Search"]')
        self.admin_module = ('xpath', '//span[text() ="Admin"]')
        self.pim_module = ('xpath', '//span[text() ="PIM"]')
        self.leave_module = ('xpath', '//span[text() ="Leave"]')  
        self.time_module = ('xpath', '//span[text() ="Time"]')
        self.recruitment_module = ('xpath', '//span[text() ="Recruitment"]')
        self.my_info_module = ('xpath', '//span[text() ="My Info"]')
        self.performance_module = ('xpath', '//span[text() ="Performance"]')
        self.dashboard_module = ('xpath', '//span[text() ="Dashboard"]')    
        self.maintenance_module = ('xpath', '//span[text() ="Maintenance"]')
        self.claim_module = ('xpath', '//span[text() ="Claim"]')
        self.buzz_module = ('xpath', '//span[text() ="Buzz"]')  
                
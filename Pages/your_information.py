from selenium.webdriver.common.by import By

class Information:
    def __init__(self, driver):
        self.driver = driver
        self.find_title = (By.XPATH, "//span[@class='title']")
        self.firstName_textbox = (By.XPATH, "//input[@type='text']")
        self.lastName_textbox = (By.XPATH, "//input[@id='last-name']")
        self.zip_textbox = (By.XPATH, "//input[@id='postal-code']")
        self.continue_button = (By.XPATH, "//input[@type='submit']")

    def click_find_title(self):
        self.driver.find_element(*self.find_title).click()

    def enter_firstName(self, firstName):
        self.driver.find_element(*self.firstName_textbox).send_keys(firstName)

    def enter_lastName(self, lastName):
        self.driver.find_element(*self.lastName_textbox).send_keys(lastName)

    def enter_zip(self, zip):
        self.driver.find_element(*self.zip_textbox).send_keys(zip)

    def click_button(self):
        self.driver.find_element(*self.continue_button).click()

    def info(self, firstname, lastname, zip):
        self.click_find_title()
        self.enter_firstName(firstname)
        self.enter_lastName(lastname)
        self.enter_zip(zip)
        self.click_button()
        


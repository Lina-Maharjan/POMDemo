from selenium.webdriver.common.by import By

class BackHome:
    def __init__(self, driver):
        self.driver = driver
        self.click_backHome_button = (By.XPATH, "//button[text()='Back Home']")

    def click_back_button(self):
        self.driver.find_element(*self.click_backHome_button).click()

    def back_home(self):
        self.click_back_button()

        
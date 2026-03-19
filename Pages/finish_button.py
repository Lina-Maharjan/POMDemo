from selenium.webdriver.common.by import By

class FinishButton:
    def __init__(self, driver):
        self.driver = driver
        self.findTitle = (By.XPATH, "//span[@class='title']")
        self.finishButton = (By.XPATH, "//button[@id = 'finish']")

    def click_title_button(self):
        self.driver.find_element(*self.findTitle).click()

    def click_Finish_Button(self):
        self.driver.find_element(*self.finishButton).click()

    def finish(self):
        self.click_title_button()
        self.click_Finish_Button()

        

from selenium.webdriver.common.by import By

class YourCart:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.XPATH, "//button[@id='checkout']")
    

    def click_checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def cart(self):
        self.click_checkout()
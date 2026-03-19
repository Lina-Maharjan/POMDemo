from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Logout:
    def __init__(self, driver):
        self.driver = driver
        self.click_Hamburger= (By.XPATH, "//button[@type='button']")
        self.click_Logout_XPATH = ("//a[text()='Logout']")

    def click_hamburger(self):
        self.driver.find_element(*self.click_Hamburger).click()

    def click_logout(self):
        wait = WebDriverWait(self.driver, 5)
        logout_link = wait.until(EC.element_to_be_clickable((By.XPATH, self.click_Logout_XPATH)))
        logout_link.click()

    def logout(self):
        self.click_hamburger()
        self.click_logout()
        
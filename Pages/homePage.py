from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.products_button = (By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']")
        self.cart_link = (By.XPATH, "//a[@class='shopping_cart_link']")


    def click_products(self):
        self.driver.find_element(*self.products_button).click()

    def click_cart(self):
        self.driver.find_element(*self.cart_link).click()

    def homepage(self):
        self.click_products()
        self.click_cart()
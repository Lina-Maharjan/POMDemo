from selenium import webdriver
import time

from POMDemo.Pages.finish_button import FinishButton
from POMDemo.Pages.hamburger_logout import Logout
from POMDemo.Pages.backHome import BackHome
from POMDemo.Pages.login_page import LoginPage
from POMDemo.Pages.yourCart import YourCart
from POMDemo.Pages.your_information import Information
from POMDemo.Pages.homePage import HomePage

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.saucedemo.com")
driver.implicitly_wait(2)

login = LoginPage(driver)
login.enter_username("standard_user")
time.sleep(1)
login.enter_password("secret_sauce")
time.sleep(1)
login.click_login()
time.sleep(4)

        
homepage = HomePage(driver)
homepage.click_products()
time.sleep(2)
homepage.click_cart()
time.sleep(2)

yourCart = YourCart(driver)
yourCart.click_checkout()
time.sleep(1)

yourInformation = Information(driver)
yourInformation.click_find_title()
time.sleep(1)
yourInformation.enter_firstName("Lina")
time.sleep(1)
yourInformation.enter_lastName("Maharjan")
time.sleep(1)
yourInformation.enter_zip("123456")
time.sleep(1)
yourInformation.click_button()
time.sleep(2)

finish = FinishButton(driver)
finish.click_title_button()
time.sleep(1)
finish.click_Finish_Button()
time.sleep(2)

back_home = BackHome(driver)
back_home.click_back_button()
time.sleep(2)

Hamburger = Logout(driver)
Hamburger.click_hamburger()
time.sleep(1)
Hamburger.click_logout()

print("successfulllll")
time.sleep(2)
driver.quit()
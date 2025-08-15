from PageObjects.BasePage import BasePage
import time
class Login_Page(BasePage):
    def login(self, username, password):
        BasePage.type_value(self, 'input_email_xpath', username)
        BasePage.type_value(self, 'input_password_xpath', password)
        BasePage.click_button(self, 'button_submit_xpath')
        time.sleep(3)
                
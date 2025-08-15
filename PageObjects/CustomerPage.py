import time 
from PageObjects.BasePage import BasePage
class CustomerPage(BasePage):
    def customers(self, email, firstname, lastname):
        BasePage.click_button(self, 'button_customer_dropdown_xpath')
        BasePage.click_button(self,'button_customerspage_xpath')
        BasePage.type_value(self, 'input_email_customer_xpath',email)
        BasePage.type_value(self,'input_firstname_customer_xpath', firstname)
        BasePage.type_value(self,'input_lastname_customer_xpath', lastname)
        BasePage.click_button(self,'drop_isactive_xpath')
        BasePage.dropdown(self,'drop_isactive_xpath',"No")
        BasePage.enter_date(self,'button_registration_date_from_xpath',"14-08-2024")
        BasePage.enter_date(self,'button_regsitration_date_to_xpath',"14-08-2025")
        time.sleep(5)

    def Add_customer(self, email, password, firstname, lastname, company):
        BasePage.click_button(self, 'button_customer_dropdown_xpath')
        BasePage.click_button(self,'button_customerspage_xpath')
        BasePage.click_button(self,'button_Add_customer_xpath')
        BasePage.type_value(self,'input_email_xpath',email)
        BasePage.type_value(self,'input_password_xpath', password)
        BasePage.type_value(self,'input_firstname_customer_xpath', firstname)
        BasePage.type_value(self,'input_lastname_customer_xpath', lastname)
        BasePage.click_button(self,'button_Gender_male_xpath')
        BasePage.type_value(self,'input_company_name_xpath',company)
        BasePage.dropdown(self,'input_newsletter_xpath',"nopCommerce admin demo store")

        time.sleep(5)


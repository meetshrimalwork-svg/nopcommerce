from PageObjects.CustomerPage import CustomerPage
from PageObjects.LoginPage import Login_Page
class TestCustomer():
    def test_customer(self, setup):
        loginobj = Login_Page(setup)
        loginobj.login("admin@yourstore.com", "admin")
        customerobj = CustomerPage(setup)
        customerobj.Add_customer("lakshit@gmail.com","1234", "lakshit","shrimal","keuro")
        # customerobj.customers("lakshit@gmail.com", "lakshit","shrimal")

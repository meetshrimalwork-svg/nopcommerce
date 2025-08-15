from PageObjects.LoginPage import Login_Page    

class Testlogin:
    def test_signup(self, setup):
        loginobj = Login_Page(setup)
        loginobj.login("admin@yourstore.com", "admin")

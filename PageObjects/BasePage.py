# from selenium.webdriver.common.by import By
# from Utilities import ConfigReader
# class BasePage:
#     def __init__(self, driver):
#             self.driver = driver
#     def click_button(self, locator):
#             element = self.driver.find_element(By.XPATH, ConfigReader.readConfig("locators", locator))
#             element.click()

#     def type_value(self, locator, text):
#             element = self.driver.find_element(By.XPATH, ConfigReader.readConfig("locators", locator))
#             element.click()
#             element.clear()
#             element.send_keys(text)



from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities import ConfigReader
from selenium.webdriver.support.ui import Select


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # wait max 10 seconds

    def click_button(self, locator):
        xpath = ConfigReader.readConfig("locators", locator)
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.click()

    def type_value(self, locator, text):
        xpath = ConfigReader.readConfig("locators", locator)
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
        element.clear()
        element.send_keys(text)
    
    def dropdown(self, locator, text):
        xpath = ConfigReader.readConfig("locators", locator)
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
        Select(element).select_by_visible_text(text)
        
    def enter_date(self, locator, date_value):
        xpath = ConfigReader.readConfig("locators", locator)
        date_field = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        date_field.clear()
        date_field.send_keys(date_value)
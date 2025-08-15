# import pytest
# from selenium import webdriver


# @pytest.fixture()
# def setup():
#     driver = webdriver.Chrome()
#     driver.get("https://admin-demo.nopcommerce.com/login")
#     yield driver
#     driver.quit()
import pytest
import undetected_chromedriver as uc


@pytest.fixture()
def setup():
    driver = uc.Chrome()
    driver.get("https://admin-demo.nopcommerce.com/login")
    yield driver
    driver.quit()

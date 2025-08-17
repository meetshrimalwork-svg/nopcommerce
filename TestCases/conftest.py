# import pytest
# from selenium import webdriver


# @pytest.fixture()
# def setup():
#     driver = webdriver.Chrome()
#     driver.get("https://admin-demo.nopcommerce.com/login")
#     yield driver
#     driver.quit()



# import pytest
# import undetected_chromedriver as uc


# @pytest.fixture()
# def setup():
#     driver = uc.Chrome()
#     driver.get("https://admin-demo.nopcommerce.com/login")
#     yield driver
#     driver.quit()

import pytest
import undetected_chromedriver as uc

# Add a custom command-line option
def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Browser to run tests"
    )

@pytest.fixture()
def setup(request):
    browser = request.config.getoption("--browser")
    
    if browser == "chrome":
        driver = uc.Chrome()
    elif browser == "firefox":
        # example if you later want Firefox
        from selenium.webdriver import Firefox
        driver = Firefox()
    else:
        raise ValueError(f"Browser {browser} is not supported")

    driver.maximize_window()
    driver.get("https://admin-demo.nopcommerce.com/login")
    yield driver
    driver.quit()

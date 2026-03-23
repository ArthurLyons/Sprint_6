import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions

@pytest.fixture(scope='session')
def driver():
    options = FirefoxOptions()
    options.add_argument('--start-maximized')
    driver = webdriver.Firefox(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    from pages.main_page import MainPage
    return MainPage(driver)

@pytest.fixture
def faq_page(driver):
    from pages.faq_page import FAQPage
    return FAQPage(driver)
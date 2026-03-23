from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def send_keys_to_element(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)

    def is_element_visible(self, locator):
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except:
            return False

    def get_element_text(self, locator):
        element = self.find_element(locator)
        return element.text

    def wait_until(self, condition):
        self.wait.until(condition)

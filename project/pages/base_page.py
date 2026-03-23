from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_page(self, url):
        """Открыть страницу по URL"""
        self.driver.get(url)

    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url

    def switch_to_new_window(self):
        """Переключиться на новую вкладку"""
        original_window = self.driver.current_window_handle
        self.wait.until(lambda driver: len(driver.window_handles) > 1)
        new_window = [window for window in self.driver.window_handles
                       if window != original_window][0]
        self.driver.switch_to.window(new_window)

    def is_element_visible(self, locator):
        """Проверить видимость элемента"""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    def click_element(self, locator):
        """Клик по элементу"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys_to_element(self, locator, text):
        """Ввод текста в элемент"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator):
        """Получить текст элемента"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text
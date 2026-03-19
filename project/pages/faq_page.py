from locators.faq_page_locators import FAQPageLocators
from pages.base_page import BasePage

class FAQPage(BasePage):
    def click_question(self, locator):
        """Клик по вопросу в разделе FAQ"""
        self.click_element(locator)

    def is_answer_visible(self, locator):
        """Проверка видимости ответа"""
        return self.is_element_visible(locator)

    def get_answer_text(self, locator):
        """Получение текста ответа"""
        return self.get_text(locator)
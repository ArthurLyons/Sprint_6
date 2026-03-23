from pages.base_page import BasePage
from locators.faq_page_locators import FAQPageLocators
from urls import FAQ_PAGE

class FAQPage(BasePage):
    def open(self):
        self.open_page(FAQ_PAGE)  # Использовали метод из BasePage

    def click_question(self, question_locator):
        self.click_element(question_locator)

    def is_answer_visible(self, answer_locator):
        return self.is_element_visible(answer_locator)

    def get_answer_text(self, answer_locator):
        return self.get_element_text(answer_locator)
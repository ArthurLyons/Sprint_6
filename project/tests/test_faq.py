import pytest
import allure
from pages.faq_page import FAQPage
from locators.faq_page_locators import FAQPageLocators

@pytest.mark.usefixtures("driver")
class TestFAQ:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.faq_page = FAQPage(driver)
        self.driver = driver
        self.driver.get("https://qa-scooter.praktikum-services.ru/#accordion")

    @allure.title("Проверка открытия ответа на вопрос {question_num}")
    @pytest.mark.parametrize("question_num, question_locator, answer_locator", [
        (1, FAQPageLocators.QUESTION_1, FAQPageLocators.ANSWER_1),
        (2, FAQPageLocators.QUESTION_2, FAQPageLocators.ANSWER_2),
        (3, FAQPageLocators.QUESTION_3, FAQPageLocators.ANSWER_3),
        (4, FAQPageLocators.QUESTION_4, FAQPageLocators.ANSWER_4),
        (5, FAQPageLocators.QUESTION_5, FAQPageLocators.ANSWER_5),
        (6, FAQPageLocators.QUESTION_6, FAQPageLocators.ANSWER_6),
    ])
    def test_faq_dropdown(self, question_num, question_locator, answer_locator):
        with allure.step(f"Нажатие на вопрос №{question_num}"):
            self.faq_page.click_question(question_locator)

        with allure.step(f"Проверка видимости ответа на вопрос №{question_num}"):
            assert self.faq_page.is_answer_visible(answer_locator), \
                f"Ответ на вопрос №{question_num} не открылся"


        answer_text = self.faq_page.get_answer_text(answer_locator)
        assert len(answer_text) > 0, f"Ответ на вопрос №{question_num} пустой"
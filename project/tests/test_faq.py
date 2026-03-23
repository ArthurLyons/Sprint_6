import pytest
import allure
from pages.faq_page import FAQPage
from data import QUESTIONS_DATA  # должен содержать маппинг вопросов и ответов
from urls import FAQ_PAGE

@pytest.mark.usefixtures("driver")
class TestFAQ:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.faq_page = FAQPage(driver)
        self.faq_page.open()

    @allure.title("Проверка открытия ответа на вопрос №{question_num}")
    @pytest.mark.parametrize("question_num, question_locator, answer_locator", QUESTIONS_DATA)
    def test_faq_question_opens(self, question_num, question_locator, answer_locator):
        with allure.step(f"Нажатие на вопрос №{question_num}"):
            self.faq_page.click_question(question_locator)

        with allure.step(f"Проверка видимости ответа на вопрос №{question_num}"):
            assert self.faq_page.is_answer_visible(answer_locator), \
                f"Ответ на вопрос №{question_num} не открылся"

    @allure.title("Проверка текста ответа на вопрос №{question_num}")
    @pytest.mark.parametrize("question_num, question_locator, answer_locator", QUESTIONS_DATA)
    def test_faq_answer_text_not_empty(self, question_num, question_locator, answer_locator):
        with allure.step(f"Нажатие на вопрос №{question_num}"):
            self.faq_page.click_question(question_locator)

        with allure.step(f"Проверка непустоты текста ответа №{question_num}"):
            answer_text = self.faq_page.get_answer_text(answer_locator)
            assert len(answer_text) > 0, f"Ответ на вопрос №{question_num} пустой"
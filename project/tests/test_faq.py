import pytest
import allure
from data import QUESTIONS_DATA
from urls import FAQ_PAGE

@allure.title("Открытие страницы FAQ")
def test_open_faq_page(faq_page):
    with allure.step("Открытие страницы FAQ"):
        faq_page.open()

    with allure.step("Проверка URL страницы FAQ"):
        current_url = faq_page.get_current_url()
        assert FAQ_PAGE in current_url, \
            f"Страница FAQ не открылась. Ожидаемый URL: {FAQ_PAGE}, текущий: {current_url}"

@allure.title("Проверка видимости ответов на вопросы FAQ")
@pytest.mark.parametrize("question_locator, answer_locator", QUESTIONS_DATA)
def test_faq_questions_and_answers(faq_page, question_locator, answer_locator):
    with allure.step("Открытие страницы FAQ"):
        faq_page.open()

    with allure.step(f"Клик на вопрос: {question_locator}"):
        faq_page.click_question(question_locator)

    with allure.step(f"Проверка видимости ответа на вопрос {question_locator}"):
        assert faq_page.is_answer_visible(answer_locator), \
            f"Ответ на вопрос {question_locator} не отображается"

    with allure.step(f"Получение текста ответа на вопрос {question_locator}"):
        answer_text = faq_page.get_answer_text(answer_locator)
        allure.attach(
            answer_text,
            name=f"Текст ответа на вопрос {question_locator}",
            attachment_type=allure.attachment_type.TEXT
        )
        assert len(answer_text) > 0, \
            f"Текст ответа на вопрос {question_locator} пуст"
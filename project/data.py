# data.py
from locators.main_page_locators import MainPageLocators  # ← НОВЫЙ ИМПОРТ


ORDER_DATA_SET_1 = {
    "name": "Иван",
    "surname": "Петров",
    "address": "ул. Ленина, 1",
    "station": "Тверская",
    "phone": "+79991234567"
}

ORDER_DATA_SET_2 = {
    "name": "Мария",
    "surname": "Сидорова",
    "address": "пр. Мира, 10",
    "station": "Савёловская",
    "phone": "+79997654321"
}

# Для FAQ — маппинг вопросов и ответов
QUESTIONS_DATA = [
    (1, MainPageLocators.QUESTION_1, MainPageLocators.ANSWER_1),
    (2, MainPageLocators.QUESTION_2, MainPageLocators.ANSWER_2),
]
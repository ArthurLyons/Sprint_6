# data.py

# Данные для параметризации тестов FAQ
# Каждый кортеж: (локатор вопроса, локатор ответа)
QUESTIONS_DATA = [
    ("//div[contains(@class, 'accordion__button')][1]", "//div[contains(@class, 'accordion__panel')][1]"),
    ("//div[contains(@class, 'accordion__button')][2]", "//div[contains(@class, 'accordion__panel')][2]"),
    # Добавьте остальные вопросы по аналогии
]

# Наборы данных для заказа
ORDER_DATA_SET_1 = {
    "name": "Иван",
    "surname": "Петров",
    "address": "г. Москва, ул. Ленина, д. 1",
    "station": "Сокол",
    "phone": "+79991234567"
}

ORDER_DATA_SET_2 = {
    "name": "Анна",
    "surname": "Сидорова",
    "address": "г. Санкт‑Петербург, Невский пр., д. 25",
    "station": "Гостиный Двор",
    "phone": "+79997654321"
}
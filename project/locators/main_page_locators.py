# locators/main_page_locators.py
from selenium.webdriver.common.by import By

class MainPageLocators:
    QUESTION_1 = (By.ID, "question-1")
    ANSWER_1 = (By.ID, "answer-1")
    QUESTION_2 = (By.ID, "question-2")
    ANSWER_2 = (By.ID, "answer-2")

    # Остальные локаторы...
    ORDER_BUTTON_TOP = (By.XPATH, "//button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[2]")
    NAME_INPUT = (By.ID, "name")
    SURNAME_INPUT = (By.ID, "surname")
    ADDRESS_INPUT = (By.ID, "address")
    STATION_INPUT = (By.ID, "station")
    PHONE_INPUT = (By.ID, "phone")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    SUCCESS_POPUP = (By.CLASS_NAME, "success-popup")
    SAMOKAT_LOGO = (By.CLASS_NAME, "samokat-logo")
    YANDEX_LOGO = (By.CLASS_NAME, "yandex-logo")
from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопки заказа
    ORDER_BUTTON_TOP = (By.XPATH, "//button[contains(text(),'Заказать')][1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//button[contains(text(),'Заказать')][last()]")

    # Логотипы
    SAMOKAT_LOGO = (By.CLASS_NAME, "Header_LogoScooter__2H74v")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOa")

    # Всплывающее окно успеха
    SUCCESS_POPUP = (By.CLASS_NAME, "Order_Modal__title__3Yh1n")

    # Поля формы заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: улица, дом']")
    STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: +7']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Дальше']")
import pytest
import allure
from data import ORDER_DATA_SET_1, ORDER_DATA_SET_2
from urls import BASE_URL

@allure.title("Заказ самоката с набором данных 1 через верхнюю кнопку")
def test_order_with_data_set_1_top_button(main_page):
    with allure.step("Открытие главной страницы сервиса"):
        main_page.open()

    with allure.step("Нажатие кнопки 'Заказать' сверху"):
        main_page.click_order_button_top()

    with allure.step("Заполнение формы заказа данными набора 1"):
        main_page.fill_order_form(ORDER_DATA_SET_1)

    with allure.step("Нажатие кнопки 'Далее'"):
        main_page.click_next_button()

    with allure.step("Проверка появления всплывающего окна об успешном заказе"):
        assert main_page.is_success_popup_visible(), \
            "Всплывающее окно об успешном заказе не появилось"

@allure.title("Переход на главную страницу по клику на логотип Самоката")
def test_click_samokat_logo_redirects_to_main(main_page):
    with allure.step("Открытие главной страницы"):
        main_page.open()

    with allure.step("Клик на логотип Самоката"):
        main_page.click_samokat_logo()

    with allure.step("Проверка редиректа на главную страницу"):
        current_url = main_page.get_current_url()
        assert BASE_URL in current_url, \
            "Не произошёл редирект на главную страницу после клика на логотип"

@allure.title("Открытие Дзена по клику на логотип Яндекса")
def test_click_yandex_logo_opens_dzen(main_page):
    with allure.step("Открытие главной страницы"):
        main_page.open()

    with allure.step("Клик на логотип Яндекса"):
        main_page.click_yandex_logo()

    with allure.step("Ожидание открытия новой вкладки и переключение на неё"):
        main_page.switch_to_new_window()

    with allure.step("Проверка открытия страницы Дзена"):
        assert main_page.is_yandex_page_opened(), \
            "Не открылась главная страница Дзена"
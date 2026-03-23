import pytest
import allure
from pages.main_page import MainPage
from data import ORDER_DATA_SET_1, ORDER_DATA_SET_2
from urls import BASE_URL

@pytest.mark.usefixtures("driver")
class TestOrderFlow:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.main_page = MainPage(driver)

    @allure.title("Заказ самоката с набором данных 1 через верхнюю кнопку")
    def test_order_with_data_set_1_top_button(self):
        with allure.step("Открытие главной страницы сервиса"):
            self.main_page.open()

        with allure.step("Нажатие кнопки 'Заказать' сверху"):
            self.main_page.click_order_button_top()

        with allure.step("Заполнение формы заказа данными набора 1"):
            self.main_page.fill_order_form(ORDER_DATA_SET_1)

        with allure.step("Нажатие кнопки 'Далее'"):
            self.main_page.click_next_button()

        with allure.step("Проверка появления всплывающего окна об успешном заказе"):
            assert self.main_page.is_success_popup_visible(), \
                "Всплывающее окно об успешном заказе не появилось"

    @allure.title("Заказ самоката с набором данных 2 через нижнюю кнопку")
    def test_order_with_data_set_2_bottom_button(self):
        with allure.step("Открытие главной страницы сервиса"):
            self.main_page.open()

        with allure.step("Нажатие кнопки 'Заказать' снизу"):
            self.main_page.click_order_button_bottom()

        with allure.step("Заполнение формы заказа данными набора 2"):
            self.main_page.fill_order_form(ORDER_DATA_SET_2)

        with allure.step("Нажатие кнопки 'Далее'"):
            self.main_page.click_next_button()

        with allure.step("Проверка появления всплывающего окна об успешном заказе"):
            assert self.main_page.is_success_popup_visible(), \
                "Всплывающее окно об успешном заказе не появилось"

    @allure.title("Переход на главную страницу по клику на логотип Самоката")
    def test_click_samokat_logo_redirects_to_main(self):
        with allure.step("Открытие главной страницы"):
            self.main_page.open()

        with allure.step("Клик на логотип Самоката"):
            self.main_page.click_samokat_logo()

        with allure.step("Проверка редиректа на главную страницу"):
            # Ассерт — единственный шаг после взаимодействия
            assert BASE_URL in self.main_page.driver.current_url, \
                "Не произошёл редирект на главную страницу после клика на логотип"

    @allure.title("Открытие Дзена по клику на логотип Яндекса")
    def test_click_yandex_logo_opens_dzen(self):
        with allure.step("Открытие главной страницы"):
            self.main_page.open()

        original_window = self.main_page.driver.current_window_handle

        with allure.step("Клик на логотип Яндекса"):
            self.main_page.click_yandex_logo()


        with allure.step("Ожидание открытия новой вкладки и переключение на неё"):
            self.main_page.wait.until(
                lambda driver: len(driver.window_handles) > 1
            )
            new_window = [window for window in self.main_page.driver.window_handles
                           if window != original_window][0]
            self.main_page.driver.switch_to.window(new_window)

        with allure.step("Проверка открытия страницы Дзена"):
            # Ассерт — единственный шаг после ожидания
            assert self.main_page.is_yandex_page_opened(), \
                "Не открылась главная страница Дзена"
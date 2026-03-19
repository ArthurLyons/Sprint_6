import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from data import ORDER_DATA_SET_1, ORDER_DATA_SET_2
from locators.main_page_locators import MainPageLocators

@pytest.mark.usefixtures("driver")
class TestOrderFlow:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.main_page = MainPage(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.title("Заказ самоката с набором данных {data_set}")
    @pytest.mark.parametrize("data_set, order_button", [
        (ORDER_DATA_SET_1, "top"),
        (ORDER_DATA_SET_2, "bottom"),
    ])
    def test_order_flow(self, data_set, order_button):
        with allure.step("Открытие главной страницы сервиса"):
            self.driver.get("https://qa-scooter.praktikum-services.ru/")

        with allure.step(f"Нажатие кнопки 'Заказать' {order_button}"):
            if order_button == "top":
                self.main_page.click_order_button_top()
            else:
                self.main_page.click_order_button_bottom()

        with allure.step("Заполнение формы заказа"):
            self.main_page.fill_order_form(data_set)

        with allure.step("Проверка появления всплывающего окна об успешном заказе"):
            success_popup = self.wait.until(
                EC.visibility_of_element_located(MainPageLocators.SUCCESS_POPUP)
            )
            assert success_popup.is_displayed(), "Всплывающее окно об успешном заказе не появилось"
            popup_text = success_popup.text
            assert "Заказ оформлен" in popup_text, f"Неверный текст в popup: {popup_text}"

        with allure.step("Переход на главную страницу 'Самоката' по клику на логотип"):
            self.main_page.click_samokat_logo()
            self.wait.until(lambda driver: "qa-scooter" in driver.current_url)
            assert "qa-scooter" in self.driver.current_url, "Не вернулись на главную страницу Самоката"


        with allure.step("Переход на главную страницу Дзена по клику на логотип Яндекса"):
            original_window = self.driver.current_window_handle
            self.main_page.click_yandex_logo()

            self.wait.until(lambda d: len(d.window_handles) > 1)
            new_window = [window for window in self.driver.window_handles if window != original_window][0]
            self.driver.switch_to.window(new_window)
            self.wait.until(lambda driver: "dzen.ru" in driver.current_url)
            assert "dzen.ru" in self.driver.current_url, "Не открылась главная страница Дзена"
            self.driver.switch_to.window(original_window)

    @allure.title("Негативный сценарий: заказ с неполными данными")
    def test_order_with_incomplete_data(self):
        """Проверка обработки ошибок при заполнении формы"""
        with allure.step("Открытие главной страницы"):
            self.driver.get("https://qa-scooter.praktikum-services.ru/")
            self.main_page.click_order_button_top()

        with allure.step("Попытка отправить форму без заполнения"):
            self.main_page.click_element(MainPageLocators.NEXT_BUTTON)

        with allure.step("Проверка отображения ошибок валидации"):
            name_error_locator = (By.XPATH, "//span[text()='Поле обязательно для заполнения']")
            name_error = self.wait.until(EC.visibility_of_element_located(name_error_locator))
            assert name_error.is_displayed(), "Не отобразилась ошибка для поля 'Имя'"

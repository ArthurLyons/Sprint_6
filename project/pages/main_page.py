from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class MainPage(BasePage):
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_button_bottom(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def fill_order_form(self, data):
        """Заполнение формы заказа с использованием переданных данных"""
        self.send_keys_to_element(MainPageLocators.NAME_INPUT, data["name"])
        self.send_keys_to_element(MainPageLocators.SURNAME_INPUT, data["surname"])
        self.send_keys_to_element(MainPageLocators.ADDRESS_INPUT, data["address"])

        # Заполнение станции метро
        station_input = self.driver.find_element(*MainPageLocators.STATION_INPUT)
        station_input.click()
        station_input.send_keys(data["station"])

        # Выбор станции из выпадающего списка
        station_locator = (By.XPATH, f"//div[text()='{data['station']}']")
        self.click_element(station_locator)

        self.send_keys_to_element(MainPageLocators.PHONE_INPUT, data["phone"])
        self.click_element(MainPageLocators.NEXT_BUTTON)

    def click_samokat_logo(self):
        self.click_element(MainPageLocators.SAMOKAT_LOGO)

    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    def is_success_popup_visible(self):
        return self.is_element_visible(MainPageLocators.SUCCESS_POPUP)

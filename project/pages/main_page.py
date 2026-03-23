from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators  # ← НОВЫЙ ИМПОРТ
from selenium.webdriver.support import expected_conditions as EC
from urls import BASE_URL

class MainPage(BasePage):
    def open(self):
        self.driver.get(BASE_URL)

    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_button_bottom(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def fill_order_form(self, data):
        self.send_keys_to_element(MainPageLocators.NAME_INPUT, data["name"])
        self.send_keys_to_element(MainPageLocators.SURNAME_INPUT, data["surname"])
        self.send_keys_to_element(MainPageLocators.ADDRESS_INPUT, data["address"])
        self.send_keys_to_element(MainPageLocators.STATION_INPUT, data["station"])
        self.send_keys_to_element(MainPageLocators.PHONE_INPUT, data["phone"])

    def click_next_button(self):
        self.click_element(MainPageLocators.NEXT_BUTTON)

    def is_success_popup_visible(self):
        return self.is_element_visible(MainPageLocators.SUCCESS_POPUP)

    def get_success_popup_text(self):
        return self.get_element_text(MainPageLocators.SUCCESS_POPUP)

    def click_samokat_logo(self):
        self.click_element(MainPageLocators.SAMOKAT_LOGO)

    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    def wait_for_success_popup(self):
        self.wait_until(EC.visibility_of_element_located(MainPageLocators.SUCCESS_POPUP))

    def is_yandex_page_opened(self):
        return "dzen.ru" in self.driver.current_url

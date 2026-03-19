import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import allure
from selenium.common.exceptions import WebDriverException

@pytest.fixture
def driver():
    firefox_options = FirefoxOptions()
    firefox_options.add_argument("--start-maximized")
    firefox_options.add_argument("--no-sandbox")
    firefox_options.add_argument("--disable-dev-shm-usage")

    try:
        driver = webdriver.Firefox(options=firefox_options)
        yield driver
        driver.quit()
    except WebDriverException as e:
        print(f"Ошибка при запуске FirefoxDriver: {e}")
        raise

# Хук для Allure — добавление скриншота при падении теста
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == 'call' and rep.failed:
        try:
            allure.attach(
                item.funcargs["driver"].get_screenshot_as_png(),
                name='screenshot_on_failure',
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")
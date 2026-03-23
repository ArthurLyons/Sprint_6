import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import allure
from selenium.common.exceptions import WebDriverException

@pytest.fixture
def driver():
    # Можно сделать выбор браузера через параметр
    options = FirefoxOptions()  # 
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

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
        except Exception:
            pass  # Убрали вывод в консоль
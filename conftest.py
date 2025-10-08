import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from pages.order_page import OrderPage
from urls import Urls


@pytest.fixture
def browser():
    # Настройка опций Firefox
    firefox_options = Options()
    firefox_options.add_argument("--no-sandbox")
    firefox_options.add_argument("--disable-dev-shm-usage")
    firefox_options.add_argument("--width=1280")
    firefox_options.add_argument("--height=1080")
    
    # Используется geckodriver из PATH
    service = Service()
    
    # Инициализация драйвера
    driver = webdriver.Firefox(service=service, options=firefox_options)
    driver.implicitly_wait(10)
    
    yield driver
    
    # Закрытие браузера
    driver.quit()

@pytest.fixture
def main_page(browser):
    return MainPage(browser, Urls.MAIN_PAGE)

@pytest.fixture
def order_page(browser):
    return OrderPage(browser, Urls.MAIN_PAGE)
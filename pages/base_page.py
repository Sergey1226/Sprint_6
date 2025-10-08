from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure


class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу")
    def open(self):
        self.driver.get(self.url)

    @allure.step("Найти элемент")
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Найти кликабельный элемент")
    def find_clickable_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Найти видимый элемент")
    def find_visible_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Найти все видимые элементы")
    def find_visible_elements(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    @allure.step("Кликнуть по элементу")
    def click(self, locator):
        element = self.find_clickable_element(locator)
        element.click()

    @allure.step("Ввести текст в поле")
    def send_keys(self, locator, text):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Проверить видимость элемента")
    def is_element_displayed(self, locator, timeout=5):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()
        except TimeoutException:
            return False

    @allure.step("Получить текст элемента")
    def get_element_text(self, locator):
        element = self.find_visible_element(locator)
        return element.text

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Выполнить JavaScript скрипт")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Переключиться на окно")
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    @allure.step("Получить все handles окон")
    def get_window_handles(self):
        return self.driver.window_handles
    
    @allure.step("Получить текущее окно")
    def get_current_window_handle(self):
        return self.driver.current_window_handle



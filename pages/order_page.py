from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators.order_page_locators import OrderPageLocators
from locators.main_page_locators import MainPageLocators
import allure


class OrderPage:
    def __init__(self, driver, base_url=None):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url 
    
    @allure.step("Нажать на кнопку 'Заказать' в хедере")
    def click_order_button_header(self):
        order_btn = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_HEADER))
        order_btn.click()
        return self
    
    @allure.step("Нажать на кнопку 'Заказать' в середине страницы")
    def click_order_button_middle(self):
        order_btn = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_MIDDLE))
        self.driver.execute_script("arguments[0].scrollIntoView();", order_btn)
        order_btn.click()
        return self
    
    @allure.step("Заполнить первую часть формы заказа")
    def fill_order_form_step1(self, first_name, last_name, address, phone, metro_station=None):
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.INPUT_FIRST_NAME))
        
        # Заполняем обязательные поля
        self._input_text(OrderPageLocators.INPUT_FIRST_NAME, first_name)
        self._input_text(OrderPageLocators.INPUT_LAST_NAME, last_name)
        self._input_text(OrderPageLocators.INPUT_ADDRESS, address)
        
        # Выбор станции метро
        self._select_metro_station(metro_station)
        
        self._input_text(OrderPageLocators.INPUT_PHONE, phone)
        return self
    
    def _input_text(self, locator, text):
        """Вспомогательный метод для ввода текста"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
    
    def _select_metro_station(self, metro_station=None):
        """Вспомогательный метод для выбора станции метро"""
        metro_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.INPUT_METRO_STATION))
        metro_input.click()
        
        metro_options = self.wait.until(EC.visibility_of_all_elements_located(OrderPageLocators.METRO_STATION_OPTION))
        
        if metro_station:
            # Ищем конкретную станцию
            for station in metro_options:
                if metro_station in station.text:
                    station.click()
                    break
            else:
                # Если станция не найдена, выбираем первую
                metro_options[0].click()
        else:
            # Выбираем первую доступную станцию
            metro_options[0].click()
    
    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        next_btn = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.BUTTON_NEXT))
        next_btn.click()
        return self
    
    @allure.step("Заполнить вторую часть формы заказа")
    def fill_order_form_step2(self, rental_period=None, color="black", comment=""):
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.INPUT_DATE))
        
        # Выбор даты (сегодня)
        self._select_today_date()
        
        # Выбор срока аренды
        self._select_rental_period(rental_period)
        
        # Выбор цвета
        self._select_color(color)
        
        # Комментарий
        if comment:
            self._input_text(OrderPageLocators.INPUT_COMMENT, comment)
        
        return self
    
    def _select_today_date(self):
        """Вспомогательный метод для выбора сегодняшней даты"""
        date_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.INPUT_DATE))
        date_input.click()
        today = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.DATE_PICKER_TODAY))
        today.click()
    
    def _select_rental_period(self, rental_period=None):
        """Вспомогательный метод для выбора срока аренды"""
        period_dropdown = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.INPUT_RENTAL_PERIOD))
        period_dropdown.click()
        
        if rental_period == "сутки":
            period_option = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENTAL_PERIOD_1_DAY))
        elif rental_period == "двое суток":
            period_option = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENTAL_PERIOD_2_DAY))
        else:
            # Выбираем первый доступный вариант
            period_options = self.wait.until(EC.visibility_of_all_elements_located(OrderPageLocators.RENTAL_PERIOD_OPTION))
            period_option = period_options[0]
        
        period_option.click()
    
    def _select_color(self, color):
        """Вспомогательный метод для выбора цвета"""
        if color == "black":
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CHECKBOX_BLACK)).click()
        elif color == "grey":
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CHECKBOX_GREY)).click()
    
    @allure.step("Нажать кнопку 'Заказать' на второй странице")
    def click_order_final_button(self):
        order_btn = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.BUTTON_ORDER))
        order_btn.click()
        return self
    
    @allure.step("Подтвердить заказ (нажать 'Да')")
    def confirm_order(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.BUTTON_CONFIRM_YES))
        confirm_btn.click()
        return self
    
    @allure.step("Проверить успешное создание заказа")
    def is_order_success_displayed(self):
        try:
            success_header = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.ORDER_SUCCESS_HEADER))
            return success_header.is_displayed()
        except TimeoutException:
            return False
    
    @allure.step("Нажать кнопку 'Посмотреть статус'")
    def click_view_status_button(self):
        status_btn = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.BUTTON_VIEW_STATUS))
        status_btn.click()
        return self
    
    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        logo = self.wait.until(EC.element_to_be_clickable(MainPageLocators.LOGO_SAMOKAT))
        logo.click()
        return self
    
    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        logo = self.wait.until(EC.element_to_be_clickable(MainPageLocators.LOGO_YANDEX))
        logo.click()
        return self
    
    @allure.step("Проверить переход на Дзен")
    def is_dzen_page_opened(self):
        return "dzen.ru" in self.driver.current_url or "yandex.ru" in self.driver.current_url
    
    @allure.step("Проверить переход на главную страницу Самоката")
    def is_scooter_main_page_opened(self):
        return "qa-scooter.praktikum-services.ru" in self.driver.current_url
    
    @allure.step("Дождаться открытия нового окна и переключиться на него")
    def wait_for_new_window_and_switch(self, main_window, timeout=10):
        """Ожидает открытия нового окна и переключается на него"""
        wait = WebDriverWait(self.driver, timeout)
        
        # Ждем появления нового окна
        wait.until(lambda driver: len(driver.window_handles) > 1)
        
        # Переключаемся на новое окно
        all_windows = self.driver.window_handles
        new_window = [window for window in all_windows if window != main_window][0]
        self.driver.switch_to.window(new_window)
        return self
    
    @allure.step("Дождаться загрузки Дзен/Яндекса")
    def wait_for_dzen_page_loaded(self, timeout=10):
        """Ожидает загрузки страницы Дзен или Яндекса"""
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            lambda driver: "dzen.ru" in driver.current_url or "yandex.ru" in driver.current_url
        )
        return self
    
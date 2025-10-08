from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
import allure


class OrderPage(BasePage):
    def __init__(self, driver, url):
        super().__init__(driver, url)
    
    @allure.step("Заполнить первую часть формы заказа")
    def fill_order_form_step1(self, first_name, last_name, address, phone, metro_station=None):
        self.find_visible_element(OrderPageLocators.INPUT_FIRST_NAME)
        
        self._input_text(OrderPageLocators.INPUT_FIRST_NAME, first_name)
        self._input_text(OrderPageLocators.INPUT_LAST_NAME, last_name)
        self._input_text(OrderPageLocators.INPUT_ADDRESS, address)
        self._select_metro_station(metro_station)
        self._input_text(OrderPageLocators.INPUT_PHONE, phone)
    
    def _input_text(self, locator, text):
        self.send_keys(locator, text)
    
    def _select_metro_station(self, metro_station=None):
        self.click(OrderPageLocators.INPUT_METRO_STATION)
        metro_options = self.find_visible_elements(OrderPageLocators.METRO_STATION_OPTION)
    
        for station in metro_options:
            if metro_station and metro_station in station.text:
                station.click()
                return

        metro_options[0].click()
    
    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click(OrderPageLocators.BUTTON_NEXT)
    
    @allure.step("Заполнить вторую часть формы заказа")
    def fill_order_form_step2(self, rental_period=None, color="black", comment=""):
        self.find_visible_element(OrderPageLocators.INPUT_DATE)
        self._select_today_date()
        self._select_rental_period(rental_period)
        self._select_color(color)
        
        if comment:
            self._input_text(OrderPageLocators.INPUT_COMMENT, comment)
    
    def _select_today_date(self):
        self.click(OrderPageLocators.INPUT_DATE)
        self.click(OrderPageLocators.DATE_PICKER_TODAY)
    
    def _select_rental_period(self, rental_period=None):
        self.click(OrderPageLocators.INPUT_RENTAL_PERIOD)
        
        if rental_period == "сутки":
            self.click(OrderPageLocators.RENTAL_PERIOD_1_DAY)
        elif rental_period == "двое суток":
            self.click(OrderPageLocators.RENTAL_PERIOD_2_DAY)
        else:
            period_options = self.find_visible_elements(OrderPageLocators.RENTAL_PERIOD_OPTION)
            period_options[0].click()
    
    def _select_color(self, color):
        if color == "black":
            self.click(OrderPageLocators.CHECKBOX_BLACK)
        elif color == "grey":
            self.click(OrderPageLocators.CHECKBOX_GREY)
    
    @allure.step("Нажать кнопку 'Заказать' на второй странице")
    def click_order_final_button(self):
        self.click(OrderPageLocators.BUTTON_ORDER)
    
    @allure.step("Подтвердить заказ (нажать 'Да')")
    def confirm_order(self):
        self.click(OrderPageLocators.BUTTON_CONFIRM_YES)
    
    @allure.step("Проверить успешное создание заказа")
    def is_order_success_displayed(self):
        return self.is_element_displayed(OrderPageLocators.ORDER_SUCCESS_HEADER)
    
    @allure.step("Нажать кнопку 'Посмотреть статус'")
    def click_view_status_button(self):
        self.click(OrderPageLocators.BUTTON_VIEW_STATUS)
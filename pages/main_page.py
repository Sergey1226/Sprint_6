from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import allure


class MainPage(BasePage):
    """Page Object для главной страницы"""
    
    def __init__(self, driver, url):
        super().__init__(driver, url)
    
    
    @allure.step("Кликнуть на вопрос FAQ")
    def click_faq_question(self, question_locator):
        """Кликает на вопрос FAQ"""
        self.click(question_locator)
        
    @allure.step("Прокрутить к разделу FAQ")
    def scroll_to_faq_section(self):
        """Прокручивает страницу к разделу FAQ"""
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)    
    
    @allure.step("Проверить отображение ответа FAQ")
    def is_faq_answer_displayed(self, answer_locator):
        """Проверяет, отображается ли ответ с правильным текстом"""
        return self.is_element_displayed(answer_locator)
    
    @allure.step("Нажать на кнопку 'Заказать' в хедере")
    def click_order_button_header(self):
        """Нажимает кнопку 'Заказать' в верхней части страницы"""
        self.click(MainPageLocators.ORDER_BUTTON_HEADER)
    
    @allure.step("Нажать на кнопку 'Заказать' в середине страницы")
    def click_order_button_middle(self):
        """Нажимает кнопку 'Заказать' в середине страницы (после прокрутки)"""
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_MIDDLE)
        self.click(MainPageLocators.ORDER_BUTTON_MIDDLE)
    
    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        """Кликает на логотип Самоката для перехода на главную страницу"""
        self.click(MainPageLocators.LOGO_SAMOKAT)
    
    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        """Кликает на логотип Яндекса для перехода на Дзен"""
        self.click(MainPageLocators.LOGO_YANDEX)
    
    @allure.step("Проверить переход на Дзен")
    def is_dzen_page_opened(self):
        """Проверяет, что открылась страница Дзен или Яндекс"""
        return "dzen.ru" in self.get_current_url() or "yandex.ru" in self.get_current_url()
    
    @allure.step("Проверить переход на главную страницу Самоката")
    def is_scooter_main_page_opened(self):
        """Проверяет, что открылась главная страница Самоката"""
        return "qa-scooter.praktikum-services.ru" in self.get_current_url()
    
    @allure.step("Дождаться открытия нового окна и переключиться на него")
    def wait_for_new_window_and_switch(self, main_window, timeout=10):
        """Ожидает открытия нового окна и переключается на него"""
        self.wait.until(lambda driver: len(driver.window_handles) > 1)
        all_windows = self.get_window_handles()
        new_window = [window for window in all_windows if window != main_window][0]
        self.switch_to_window(new_window)
    
    @allure.step("Дождаться загрузки Дзен/Яндекса")
    def wait_for_dzen_page_loaded(self, timeout=10):
        """Ожидает загрузки страницы Дзен или Яндекса"""
        self.wait.until(
            lambda driver: "dzen.ru" in driver.current_url or "yandex.ru" in driver.current_url
        )
    

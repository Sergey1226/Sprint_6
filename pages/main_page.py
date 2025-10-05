from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators
import allure


class MainPage:
    """Page Object для главной страницы"""
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url
    
    @allure.step("Открыть главную страницу")
    def open(self):
        """Открывает главную страницу"""
        self.driver.get(self.base_url)
        return self
    
    @allure.step("Прокрутить к разделу FAQ")
    def scroll_to_faq_section(self):
        """Прокручивает страницу к разделу FAQ"""
        faq_section = self.wait.until(
            EC.presence_of_element_located(MainPageLocators.FAQ_SECTION)
        )
        self.driver.execute_script("arguments[0].scrollIntoView();", faq_section)
        return self
    
    @allure.step("Кликнуть на вопрос FAQ")
    def click_faq_question(self, question_locator):
        """Кликает на вопрос FAQ"""
        question = self.wait.until(EC.element_to_be_clickable(question_locator))
        question.click()
        return self
    
    @allure.step("Проверить отображение ответа FAQ")
    def is_faq_answer_displayed(self, answer_locator):
        """Проверяет, отображается ли ответ с правильным текстом"""
        try:
            answer = self.wait.until(EC.visibility_of_element_located(answer_locator))
            return answer.is_displayed()
        except:
            return False
    

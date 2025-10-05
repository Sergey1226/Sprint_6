import pytest
import allure
from locators.main_page_locators import MainPageLocators


@allure.suite("Главная страница")
@allure.feature("FAQ раздел")
class TestMainPageFAQ:
        
    # Параметры для всех вопросов FAQ
    FAQ_QUESTIONS = [
        (MainPageLocators.QUESTION_COST_AND_PAYMENT, 
         MainPageLocators.ANSWER_COST_AND_PAYMENT, 
         "Сколько это стоит? И как оплатить?"),
        
        (MainPageLocators.QUESTION_MULTIPLE_SCOOTERS, 
         MainPageLocators.ANSWER_MULTIPLE_SCOOTERS, 
         "Хочу сразу несколько самокатов! Так можно?"),
        
        (MainPageLocators.QUESTION_RENTAL_TIME, 
         MainPageLocators.ANSWER_RENTAL_TIME, 
         "Как рассчитывается время аренды?"),
        
        (MainPageLocators.QUESTION_TODAY_ORDER, 
         MainPageLocators.ANSWER_TODAY_ORDER, 
         "Можно ли заказать самокат прямо на сегодня?"),
        
        (MainPageLocators.QUESTION_EXTEND_OR_RETURN, 
         MainPageLocators.ANSWER_EXTEND_OR_RETURN, 
         "Можно ли продлить заказ или вернуть самокат раньше?"),
        
        (MainPageLocators.QUESTION_CHARGER, 
         MainPageLocators.ANSWER_CHARGER, 
         "Вы привозите зарядку вместе с самокатом?"),
        
        (MainPageLocators.QUESTION_CANCEL_ORDER, 
         MainPageLocators.ANSWER_CANCEL_ORDER, 
         "Можно ли отменить заказ?"),
        
        (MainPageLocators.QUESTION_OUTSIDE_MKAD, 
         MainPageLocators.ANSWER_OUTSIDE_MKAD, 
         "Я жизу за МКАДом, привезёте?")
    ]

    @pytest.mark.parametrize("question_locator,answer_locator,question_text", FAQ_QUESTIONS)
    @allure.title("Тест FAQ: {question_text}")
    def test_faq_question(self, main_page, question_locator, answer_locator, question_text):
        """
        Проверка, что при нажатии на вопрос FAQ открывается соответствующий текст
        """
        with allure.step(f"Проверить вопрос: '{question_text}'"):
            (main_page.open()
               .scroll_to_faq_section()
               .click_faq_question(question_locator))
            
            assert main_page.is_faq_answer_displayed(answer_locator), \
                f"Ответ на вопрос '{question_text}' не отображается"
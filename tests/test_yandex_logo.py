import allure

@allure.suite("Навигация") 
@allure.feature("Логотип Яндекса")
class TestYandexLogo:

    @allure.title("Переход на Дзен по логотипу Яндекса")
    def test_yandex_logo_redirect_to_dzen(self, main_page):
        """
        Проверить: если нажать на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена.
        """
        with allure.step("1. Открыть главную страницу"):
            main_page.open()

        with allure.step("2. Начать оформление заказа через хедер"):
            main_page.click_order_button_header()

        with allure.step("3. Запомнить текущее окно"):
            main_window = main_page.get_current_window_handle()

        with allure.step("4. Нажать на логотип Яндекса"):
            main_page.click_yandex_logo()

        with allure.step("5. Дождаться открытия нового окна и переключиться"):
            main_page.wait_for_new_window_and_switch(main_window)

        with allure.step("6. Дождаться загрузки Дзен/Яндекса"):
            main_page.wait_for_dzen_page_loaded()

        with allure.step("7. Проверить переход на Дзен"):
            assert main_page.is_dzen_page_opened(), \
                "Не перешли на Дзен или Яндекс"
import allure

@allure.suite("Навигация")
@allure.feature("Логотип Самоката")
class TestScooterLogo:

    @allure.title("Переход на главную страницу по логотипу Самоката")
    def test_scooter_logo_redirect_to_main_page(self, main_page):
        """
        Проверить: если нажать на логотип «Самоката», попадёшь на главную страницу «Самоката».
        """
        with allure.step("1. Открыть главную страницу"):
            main_page.open()

        with allure.step("2. Начать оформление заказа через хедер"):
            main_page.click_order_button_header()

        with allure.step("3. Нажать на логотип Самоката"):
            main_page.click_scooter_logo()

        with allure.step("4. Проверить переход на главную страницу Самоката"):
            assert main_page.is_scooter_main_page_opened(), \
                "Не перешли на главную страницу Самоката"
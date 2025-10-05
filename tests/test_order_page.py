import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data.order_data import OrderData


@allure.suite("Тесты страницы заказа")
@allure.feature("Оформление заказа")
class TestOrderPage:

    @pytest.mark.parametrize("order_data", [OrderData.ORDER_1, OrderData.ORDER_2])
    @allure.title("Полный процесс заказа через кнопку в хедере - {order_data[first_name]} {order_data[last_name]}")
    def test_complete_order_flow_via_header(self, order_page, order_data):
        """
        Полный процесс заказа от начала до конца через кнопку в хедере
        с параметризацией для разных наборов данных
        """
        with allure.step("1. Открыть главную страницу"):
            order_page.driver.get(order_page.base_url)

        with allure.step("2. Нажать кнопку 'Заказать' в хедере"):
            order_page.click_order_button_header()

        self._complete_order_flow(order_page, order_data)

    @pytest.mark.parametrize("order_data", [OrderData.ORDER_1, OrderData.ORDER_2])
    @allure.title("Полный процесс заказа через кнопку в середине страницы - {order_data[first_name]} {order_data[last_name]}")
    def test_complete_order_flow_via_middle(self, order_page, order_data):
        """
        Полный процесс заказа от начала до конца через кнопку в середине страницы
        с параметризацией для разных наборов данных
        """
        with allure.step("1. Открыть главную страницу"):
            order_page.driver.get(order_page.base_url)

        with allure.step("2. Нажать кнопку 'Заказать' в середине страницы"):
            order_page.click_order_button_middle()

        self._complete_order_flow(order_page, order_data)

    def _complete_order_flow(self, order_page, order_data):
        """
        Общая логика завершения заказа (шаги 3-16)
        Используется в обоих тестах
        """
        with allure.step("3-7. Заполнить первую часть формы заказа"):
            order_page.fill_order_form_step1(
                first_name=order_data["first_name"],
                last_name=order_data["last_name"],
                address=order_data["address"],
                phone=order_data["phone"],
                metro_station=order_data["metro_station"]
            )

        with allure.step("8. Нажать кнопку 'Далее'"):
            order_page.click_next_button()

        with allure.step("9-11. Заполнить детали аренды"):
            order_page.fill_order_form_step2(
                rental_period=order_data["rental_period"],
                color=order_data["color"],
                comment=order_data["comment"]
            )

        with allure.step("12. Нажать кнопку 'Заказать' на второй странице"):
            order_page.click_order_final_button()

        with allure.step("13. Подтвердить заказ"):
            order_page.confirm_order()

        with allure.step("14. Проверить успешное оформление заказа"):
            assert order_page.is_order_success_displayed(), "Заказ не был успешно оформлен"

        with allure.step("15. Нажать кнопку 'Посмотреть статус'"):
            order_page.click_view_status_button()

        if order_data == OrderData.ORDER_1:
            with allure.step("16. Для первого набора: проверить логотип Самоката"):
                order_page.click_scooter_logo()
                assert order_page.is_scooter_main_page_opened(), \
                    "Не перешли на главную страницу Самоката"

        elif order_data == OrderData.ORDER_2:
            with allure.step("16. Для второго набора: проверить логотип Яндекса"):
                main_window = order_page.driver.current_window_handle
                order_page.click_yandex_logo()
                order_page.wait_for_new_window_and_switch(main_window)
                order_page.wait_for_dzen_page_loaded()
                assert order_page.is_dzen_page_opened(), \
                    "Не перешли на Дзен или Яндекс"
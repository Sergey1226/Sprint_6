import allure
from data.order_data import OrderData


@allure.suite("Оформление заказа")
@allure.feature("Заказ через хедер")
class TestOrderHeader:

    @allure.title("Полный процесс заказа через кнопку в хедере")
    def test_complete_order_via_header(self, main_page, order_page):

        order_data = OrderData.ORDER_1
        
        with allure.step("1. Открыть главную страницу"):
            main_page.open()

        with allure.step("2. Нажать кнопку 'Заказать' в хедере"):
            main_page.click_order_button_header()
            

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
        
     
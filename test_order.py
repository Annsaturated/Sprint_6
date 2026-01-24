import allure
import pytest
from main_page import MainPage
from order_page import OrderPage
from data import ORDER_DATA_SETS
import time

@pytest.mark.order
@allure.epic("Заказ самоката")
@allure.feature("Позитивный сценарий заказа")
class TestOrderFlow:
    
    @allure.story("Заказ через разные точки входа")
    @allure.title("Заказ самоката - набор данных {data_index}")
    @pytest.mark.parametrize("order_data, order_button", 
        [
            (ORDER_DATA_SETS[0], "top"),
            (ORDER_DATA_SETS[0], "bottom"),
            (ORDER_DATA_SETS[1], "top"),
            (ORDER_DATA_SETS[1], "bottom")
        ],
        ids=[
            "set1_top_button",
            "set1_bottom_button",
            "set2_top_button", 
            "set2_bottom_button"
        ]
    )
    def test_order_scooter_positive_flow(self, driver, order_data, order_button):
        # Позитивный сценарий заказа самоката через разные точки входа с разными наборами данных
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        time.sleep(2)
        
        with allure.step(f"Нажать кнопку 'Заказать' ({order_button})"):
            if order_button == "first":
                main_page.click_first_order_button()
            else:
                main_page.click_second_order_button()
        
        time.sleep(2)
        
        with allure.step("Заполнить форму данных клиента"):
            order_page.fill_customer_info(
                name=order_data.customer.name,
                surname=order_data.customer.surname,
                address=order_data.customer.address,
                phone=order_data.customer.phone
            )
        
        with allure.step("Нажать 'Далее'"):
            order_page.click_next_button()
        
        with allure.step("Заполнить форму данных аренды"):
            order_page.fill_rental_info(
                delivery_date=order_data.rental.delivery_date,
                rental_period=order_data.rental.rental_period,
                color=order_data.rental.color,
                comment=order_data.rental.comment
            )
        
        with allure.step("Нажать 'Заказать'"):
            order_page.click_order_button()
        
        with allure.step("Подтвердить заказ"):
            order_page.confirm_order()
        
        with allure.step("Проверить наличие модального окна с подтверждением"):
            assert order_page.is_order_confirmed(), "Модальное окно подтверждения заказа не появилось"
        
        with allure.step("Проверить текст подтверждения"):
            confirmation_text = order_page.get_order_confirmation_text()
            assert "Заказ оформлен" in confirmation_text, f"Ожидался текст 'Заказ оформлен', но получен: {confirmation_text}"
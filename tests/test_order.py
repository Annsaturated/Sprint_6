import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA_SETS, OrderData

@allure.epic("Заказ самоката")
@allure.feature("Позитивный сценарий заказа")
class TestOrderFlow:
    
    @allure.story("Заказ через верхнюю кнопку")
    @pytest.mark.parametrize("order_data", 
        [
            ORDER_DATA_SETS[0],
            ORDER_DATA_SETS[1]
        ],
        ids=["dataset_1_top", "dataset_2_top"]
    )
    def test_order_via_top_button(self, driver, order_data):
        # Заказ самоката через верхнюю кнопку 'Заказать'
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open()
        
        with allure.step("Нажать верхнюю кнопку 'Заказать'"):
            main_page.click_first_order_button()
        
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
        
        with allure.step("Проверить текст подтверждения"):
            confirmation_text = order_page.get_order_confirmation_text()
            assert "Заказ оформлен" in confirmation_text, \
                f"Ожидался текст 'Заказ оформлен', но получен: {confirmation_text}"
    
    @allure.story("Заказ через нижнюю кнопку")  
    @pytest.mark.parametrize("order_data",
        [
            ORDER_DATA_SETS[0],
            ORDER_DATA_SETS[1]
        ],
        ids=["dataset_1_bottom", "dataset_2_bottom"]
    )
    def test_order_via_bottom_button(self, driver, order_data):
        # Заказ самоката через нижнюю кнопку 'Заказать'
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open()
        
        with allure.step("Нажать нижнюю кнопку 'Заказать'"):
            main_page.click_second_order_button()
        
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
        
        with allure.step("Проверить текст подтверждения"):
            confirmation_text = order_page.get_order_confirmation_text()
            assert "Заказ оформлен" in confirmation_text, \
                f"Ожидался текст 'Заказ оформлен', но получен: {confirmation_text}"
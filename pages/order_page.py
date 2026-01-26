from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
import pytest
from locators.locators_order_page import OrderPageLocators
from locators.locators_main_page import MainPageLocators


class OrderPage(BasePage):
    
    @allure.step("Заполнить данные клиента: имя={name}, фамилия={surname}, адрес={address}, телефон={phone}")
    def fill_customer_info(self, name, surname, address, phone):
        self.find_element(OrderPageLocators.NAME_INPUT).send_keys(name)
        self.find_element(OrderPageLocators.SURNAME_INPUT).send_keys(surname)
        self.find_element(OrderPageLocators.ADDRESS_INPUT).send_keys(address)
        self.find_element(OrderPageLocators.PHONE_INPUT).send_keys(phone)
        
        # Выбор станции метро
        self.find_element(OrderPageLocators.METRO_STATION_INPUT).click()
        self.click_element(OrderPageLocators.METRO_STATION_OPTION)
    
    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)
    
    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)
    
    @allure.step("Проверить наличие модального окна с подтверждением")
    def is_order_confirmed(self):
        return self.wait_for_element(OrderPageLocators.ORDER_MODAL, timeout=5)
    
    @allure.step("Получить текст подтверждения заказа")
    def get_order_confirmation_text(self):
        return self.get_text(OrderPageLocators.ORDER_SUCCESS_TEXT)
    

    @allure.step("Заполнить данные аренды: дата={delivery_date}, период={rental_period}, цвет={color}, комментарий={comment}")
    def fill_rental_info(self, delivery_date, rental_period, color, comment):
    # Дата доставки 
        date_field = self.find_element(OrderPageLocators.DATE_INPUT)
        date_field.click()
        
        self.click_element(OrderPageLocators. TODAY_DATE_OPTION)
    
    # Период аренды
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
    
    # Выбор конкретного периода
        period_locator = self._get_rental_period_locator(rental_period)
        if period_locator:
            self.click_element(period_locator)
    
    # Выбор цвета
        if color == "серая безысходность":
            self.click_element(OrderPageLocators.COLOR_GRAY_CHECKBOX)
        elif color == "чёрный жемчуг":
            self.click_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)
    
    # Комментарий (только если не None)
        if comment:
            self.find_element(OrderPageLocators.COMMENT_INPUT).send_keys(comment)
    
    def _get_rental_period_locator(self, period_text):
        
        period_mapping = {
            "трое суток": OrderPageLocators.RENTAL_PERIOD_3_DAYS,
            "двое суток": OrderPageLocators.RENTAL_PERIOD_2_DAYS,
            "сутки": OrderPageLocators.RENTAL_PERIOD_1_DAY,
        }
        return period_mapping.get(period_text.lower())
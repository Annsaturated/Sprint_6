from selenium.webdriver.common.by import By
from base_page import BasePage
import allure

class OrderPage(BasePage):
    # Форма заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION_OPTION = (By.XPATH, "//div[@class='select-search__select']//li[1]")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    # Форма заказа - Про аренду
    DELIVERY_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    TODAY_DATE_OPTION = (By.XPATH, "//div[contains(@class, 'react-datepicker__day--today')]")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[text()='* Срок аренды']")
    RENTAL_PERIOD_OPTION = "//div[text()='{period}']"
    COLOR_CHECKBOX = "//label[contains(@class, 'Checkbox_Label') and text()='{color}']"
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Заказать']")
    
    # Окно подтверждения заказа
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
    ORDER_SUCCESS_TEXT = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
    
    @allure.step("Заполнить данные клиента: имя={name}, фамилия={surname}, адрес={address}, телефон={phone}")
    def fill_customer_info(self, name, surname, address, phone):
        self.find_element(self.NAME_INPUT).send_keys(name)
        self.find_element(self.SURNAME_INPUT).send_keys(surname)
        self.find_element(self.ADDRESS_INPUT).send_keys(address)
        self.find_element(self.PHONE_INPUT).send_keys(phone)
        
        # Выбор станции метро
        self.find_element(self.METRO_STATION_INPUT).click()
        self.click_element(self.METRO_STATION_OPTION)
    
    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click_element(self.NEXT_BUTTON)
    
    @allure.step("Заполнить данные аренды: дата={delivery_date}, период={rental_period}, цвет={color}, комментарий={comment}")
    def fill_rental_info(self, delivery_date=None, rental_period="сутки", color="чёрный жемчуг", comment="скорее"):
        # Выбор даты
        self.find_element(self.DELIVERY_DATE_INPUT).click()
        if delivery_date:
            self.find_element(self.DELIVERY_DATE_INPUT).send_keys(delivery_date)
        else:
            self.click_element(self.TODAY_DATE_OPTION)
        
        # Выбор периода аренды
        self.click_element(self.RENTAL_PERIOD_DROPDOWN)
        period_locator = (By.XPATH, self.RENTAL_PERIOD_OPTION.format(period=rental_period))
        self.click_element(period_locator)
        
        # Выбор цвета
        color_locator = (By.XPATH, self.COLOR_CHECKBOX.format(color=color))
        self.click_element(color_locator)
        
        # Ввод комментария
        if comment:
            self.find_element(self.COMMENT_INPUT).send_keys(comment)
    
    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self):
        self.click_element(self.ORDER_BUTTON)
    
    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element(self.CONFIRM_BUTTON)
    
    @allure.step("Проверить наличие модального окна с подтверждением")
    def is_order_confirmed(self):
        return self.wait_for_element(self.ORDER_MODAL, timeout=5)
    
    @allure.step("Получить текст подтверждения заказа")
    def get_order_confirmation_text(self):
        return self.get_text(self.ORDER_SUCCESS_TEXT)
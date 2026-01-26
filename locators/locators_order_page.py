from selenium.webdriver.common.by import By

class OrderPageLocators:
    # Форма заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION_OPTION = (By.XPATH, "//div[@class='select-search__select']//li[1]")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    COLOR_GRAY_CHECKBOX = (By.ID, "grey")  # или (By.XPATH, "//input[@id='grey']")
    COLOR_BLACK_CHECKBOX = (By.ID, "black")  # или (By.XPATH, "//input[@id='black']")
    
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
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[text()='* Срок аренды']")
    
    # Периоды аренды
    RENTAL_PERIOD_1_DAY = (By.XPATH, "//div[text()='сутки']")
    RENTAL_PERIOD_2_DAYS = (By.XPATH, "//div[text()='двое суток']")
    RENTAL_PERIOD_3_DAYS = (By.XPATH, "//div[text()='трое суток']")
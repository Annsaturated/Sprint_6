from selenium.webdriver.common.by import By

class MainPageLocators:
    # Cекция вопросов о важном
    FAQ_SECTION = (By.XPATH, "//div[contains(@class, 'Home_FAQ')]")
    FAQ_QUESTIONS = (By.XPATH, "//div[contains(@class, 'accordion__item')]")
    FAQ_QUESTION_BUTTON = "//div[@id='accordion__heading-{index}']"
    FAQ_ANSWER = "//div[@id='accordion__panel-{index}']"

    # Cookie-баннер
    COOKIE_BANNER = (By.ID, "rcc-confirm-button")
    
    # Кнопки заказа
    ORDER_BUTTON_FIRST = (By.CSS_SELECTOR, "button.Button_Button__ra12g")
    ORDER_BUTTON_SECOND = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM']")

    # Логотипы
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[@class='Header_LogoYandex__3TSOI']")

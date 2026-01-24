from selenium.webdriver.common.by import By
from base_page import BasePage
import allure
import time

class MainPage(BasePage):
    # Cекция вопросов о важном
    FAQ_SECTION = (By.XPATH, "//div[contains(@class, 'Home_FAQ')]")
    FAQ_QUESTIONS = (By.XPATH, "//div[contains(@class, 'accordion__item')]")
    FAQ_QUESTION_BUTTON = "//div[@id='accordion__heading-{index}']"
    FAQ_ANSWER = "//div[@id='accordion__panel-{index}']"

    # Cookie-баннер
    COOKIE_BANNER = (By.ID, "rcc-confirm-button")
    
    # Кнопки заказа
    ORDER_BUTTON_FIRST = (By.CSS_SELECTOR, "#root > div > div.Header_Header__214zg > div.Header_Nav__AGCXC > button.Button_Button__ra12g")
    ORDER_BUTTON_SECOND = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM']")
    
    # Логотипы
    SCOOTER_LOGO = (By.XPATH, "//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, "//a[@class='Header_LogoYandex__3TSOI']")

    @allure.step("Закрыть cookie-баннер, если есть")
    def close_cookie_banner(self):
        try:
            cookie_button = EC.element_to_be_clickable(self.COOKIE_BANNER)
            if cookie_button.is_displayed():
                self.driver.execute_script("arguments[0].click();", cookie_button)
                print("Cookie-баннер закрыт")
                time.sleep(0.3)
        except:
            pass  # Если нет баннера - ничего не делаем
    
    @allure.step("Нажать на вопрос с индексом {index}")
    def click_question(self, index):
        self.close_cookie_banner()
        question_locator = (By.XPATH, self.FAQ_QUESTION_BUTTON.format(index=index))
        question_element = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question_element)
        self.click_element(question_locator)
    
    @allure.step("Получить текст ответа для вопроса {index}")
    def get_answer_text(self, index):
        answer_locator = (By.XPATH, self.FAQ_ANSWER.format(index=index))
        return self.get_text(answer_locator)
    
    @allure.step("Проверить, что ответ виден для вопроса {index}")
    def is_answer_visible(self, index):
        answer_locator = (By.XPATH, self.FAQ_ANSWER.format(index=index))
        return self.wait_for_element(answer_locator, timeout=3)
    
    @allure.step("Нажать верхнюю кнопку заказа")
    def click_first_order_button(self):
        time.sleep(0.5)
        self.click_element(self.ORDER_BUTTON_FIRST)
    
    @allure.step("Нажать нижнюю кнопку заказа")
    def click_second_order_button(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        element = self.find_element(self.ORDER_BUTTON_SECOND)
        self.scroll_to_element(element)
        time.sleep(0.5)
        self.click_element(self.ORDER_BUTTON_SECOND)
      
    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)
    
    @allure.step("Нажать на логотип Яндекс")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)
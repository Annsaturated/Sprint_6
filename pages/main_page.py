from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
from urls import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
from locators.locators_main_page import MainPageLocators

class MainPage(BasePage):
 
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Закрыть cookie-баннер, если есть")
    def close_cookie_banner(self):
        with allure.step("Проверить наличие cookie-баннера"):
            try:
                cookie_button = self.wait.until(
                    EC.element_to_be_clickable(self.COOKIE_BANNER)
                )
                if cookie_button.is_displayed():
                    with allure.step("Закрыть cookie-баннер"):
                        self.execute_script("arguments[0].click();", cookie_button)
                        # Вместо print используем allure.attach для отчёта
                        allure.attach(
                            "Cookie-баннер успешно закрыт",
                            name="Cookie banner closed",
                            attachment_type=allure.attachment_type.TEXT
                        )
            except:
                # Если нет баннера - ничего не делаем, логируем в отчёт
                allure.attach(
                    "Cookie-баннер не найден или не отображается",
                    name="No cookie banner",
                    attachment_type=allure.attachment_type.TEXT
                )
    
    @allure.step("Нажать на вопрос с индексом {index}")
    def click_question(self, index):
        self.close_cookie_banner()
        
        faq_section = self.find_element(MainPageLocators.FAQ_SECTION)
        self.scroll_to_element(faq_section)

        question_locator = (By.XPATH, MainPageLocators.FAQ_QUESTION_BUTTON.format(index=index))

        with allure.step(f"Найти вопрос с индексом {index}"):
            question_element = self.find_element(question_locator)
    
        with allure.step("Прокрутить страницу к вопросу"):
            self.scroll_to_element(question_element)
    
        with allure.step("Кликнуть на вопрос"):
            element = self.find_element(question_locator)
            self.execute_script("arguments[0].click();", element)
    
    # Ожидаем открытия ответа
        with allure.step("Ожидать открытия ответа"):
            answer_locator = (By.XPATH, MainPageLocators.FAQ_ANSWER.format(index=index))
            self.wait_for_element(answer_locator, timeout=5)
    
    @allure.step("Получить текст ответа для вопроса {index}")
    def get_answer_text(self, index):
        answer_locator = (By.XPATH, MainPageLocators.FAQ_ANSWER.format(index=index))
        return self.get_text(answer_locator)
    
    @allure.step("Проверить, что ответ виден для вопроса {index}")
    def is_answer_visible(self, index):
        answer_locator = (By.XPATH, MainPageLocators.FAQ_ANSWER.format(index=index))
        return self.wait_for_element(answer_locator, timeout=3)
    
    @allure.step("Нажать верхнюю кнопку заказа")
    def click_first_order_button(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_FIRST)
    
    @allure.step("Нажать нижнюю кнопку заказа")
    def click_second_order_button(self):
        with allure.step("Прокрутить к нижней части страницы"):
            element = self.find_element(MainPageLocators.ORDER_BUTTON_SECOND)
            self.execute_script("arguments[0].click();", element)
    
    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
         self.click_element(MainPageLocators.SCOOTER_LOGO)
    
    @allure.step("Кликнуть на логотип Яндекс и переключиться на Dzen")
    def click_yandex_logo(self):
        # Запоминаем текущее окно
        original_window = self.get_current_window_handle()
        
        # Кликаем на логотип
        self.click_element(MainPageLocators.YANDEX_LOGO)
        
        # Ждем открытия нового окна
        self.wait_for_new_window()
        
        # Переключаемся на новое окно (Dzen)
        self.switch_to_new_window()
        
        # Ждем загрузки Dzen
        self.wait_for_url_contains("dzen.ru")
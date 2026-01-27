from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure
from urls import BASE_URL

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(BASE_URL)
        return self
    
    @allure.step("Получить все handles окон")
    def get_window_handles(self):
        return self.driver.window_handles
    
    def close_current_window(self):
        # Закрыть текущее окно
        self.driver.close()

    def switch_to_window(self, window_handle):
    # Переключиться на указанное окно
        self.driver.switch_to.window(window_handle)
    
    def find_element(self, locator):
        with allure.step(f"Поиск элемента {locator}"):
            return self.wait.until(EC.visibility_of_element_located(locator))
        
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def scroll_to_element_by_locator(self, locator):
    # Прокрутить до элемента по локатору
        with allure.step(f"Прокрутка до элемента {locator}"):
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].scrollIntoView();", element)
 
    def click_element(self, locator):
        with allure.step(f"Клик по элементу {locator}"):
            element = self.find_element(locator)
            element.click()
    
    def get_text(self, locator):
        with allure.step(f"Получение текста из элемента {locator}"):
            element = self.find_element(locator)
            return element.text
    
    def wait_for_element(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def switch_to_new_window(self):
        original_window = self.driver.current_window_handle
        for window_handle in self.driver.window_handles:
            if window_handle != original_window:
                self.driver.switch_to.window(window_handle)
                break
    
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Ожидание, что URL содержит '{text}' (таймаут: {timeout} сек)")
    def wait_for_url_contains(self, text, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            lambda d: text in d.current_url
        )
    
    @allure.step("Получить handle текущего окна")
    def get_current_window_handle(self):
        return self.driver.current_window_handle
    
    @allure.step("Ожидание нового окна (таймаут: {timeout} сек)")
    def wait_for_new_window(self, timeout=20): 
        original_handles_count = len(self.get_window_handles())

        def new_window_opened(driver):
            return len(driver.window_handles) > original_handles_count
        
        WebDriverWait(self.driver, timeout).until(new_window_opened)
    
    @allure.step("Выполнить JavaScript: {script}")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

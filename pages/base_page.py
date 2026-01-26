from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure
from urls import BASE_URL
from locators.locators_main_page import MainPageLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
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
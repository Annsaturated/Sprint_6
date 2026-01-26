import allure
import pytest
from pages.main_page import MainPage
from urls import BASE_URL

@allure.epic("Главная страница")
class TestLogoNavigation:
    
    @allure.story("Навигация лого")
    def test_scooter_logo_navigation(self, driver):
        #Тест для проверки перехода на главную страницу с лого Самоката
        main_page = MainPage(driver)
        main_page.open()
  
        # Кликаем и проверяем
        main_page.click_scooter_logo()
        
        # Проверяем URL через метод BasePage
        current_url = main_page.get_current_url()
        assert current_url == BASE_URL, \
            f"Логотип Самоката должен вести на {BASE_URL}, но ведет на {current_url}"
    
    @allure.story("Навигация лого") 
    def test_yandex_logo_navigation(self, driver):
        main_page = MainPage(driver)
        main_page.open()
    
        original_window = driver.current_window_handle
    
        main_page.click_yandex_logo()
    
        from selenium.webdriver.support.ui import WebDriverWait
    
        WebDriverWait(driver, 20).until(lambda d: len(d.window_handles) > 1)
    
        for window in driver.window_handles:
            if window != original_window:
                driver.switch_to.window(window)
            break
    
        WebDriverWait(driver, 20).until(lambda d: "dzen.ru" in d.current_url)
    
        assert "dzen.ru" in driver.current_url, \
            f"Логотип Яндекс должен открывать Дзен (dzen.ru), но открыл: {driver.current_url}"
        
        driver.close()
        driver.switch_to.window(original_window)
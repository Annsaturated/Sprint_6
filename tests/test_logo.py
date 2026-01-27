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
    
    # Запоминаем текущее окно через метод Page Object
        original_window = main_page.get_current_window_handle()
    
    # Кликаем на логотип через метод Page Object
        main_page.click_yandex_logo()

        current_url = main_page.get_current_url()
    
    # Проверяем, что открылся Dzen
        assert "dzen.ru" in current_url, \
        f"Логотип Яндекс должен открывать Дзен (dzen.ru), но открыл: {current_url}"
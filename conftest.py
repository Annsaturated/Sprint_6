import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
import allure

@pytest.fixture
def driver():
    driver_path = r'C:\WebDriver\bin\geckodriver.exe' 

    # Используем локальный драйвер
    service = Service(driver_path)
    driver = webdriver.Firefox(service=service)

    driver.implicitly_wait(10)
    
     # Установим меньший размер окна
    driver.set_window_size(1366, 768)

    # Открываем главную страницу Яндекс.Самокат
    driver.get("https://qa-scooter.praktikum-services.ru/")

    # Прокрутить вниз к FAQ секции сразу
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    # Еще немного прокрутить вверх, чтобы убрать картинку
    driver.execute_script("window.scrollBy(0, -300);")

    yield driver  # Передаем драйвер в тесты
    
    driver.quit()  # Закрываем после тестов
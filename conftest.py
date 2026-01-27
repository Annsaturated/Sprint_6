import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager
from urls import BASE_URL

@pytest.fixture
def driver():
    
    # Настройки для Firefox
    firefox_options = Options()
    firefox_options.add_argument("--width=1920")
    firefox_options.add_argument("--height=1080")
    
    # Создаем драйвер Firefox
    driver = webdriver.Firefox(options=firefox_options)
    
    # Устанавливаем размер окна
    driver.maximize_window()
    
    # Возвращаем драйвер
    yield driver
    
    # Закрываем драйвер после теста
    driver.quit()

@pytest.fixture
def open_scooter_page(create_browser):
    # Открытие главной страницы Яндекс.Самокат
    driver = create_browser
    driver.get(BASE_URL)
    return driver

@pytest.fixture
def scroll_to_faq(open_scooter_page):
    #Прокрутка к FAQ разделу
    driver = open_scooter_page
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    driver.execute_script("window.scrollBy(0, -300);")
    return driver
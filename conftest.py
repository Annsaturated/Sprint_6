import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager
import allure
from urls import BASE_URL
from pages.main_page import MainPage
from data import ORDER_DATA_SETS

@pytest.fixture
def driver():
    
    # Настройки для Firefox
    firefox_options = Options()
    
    # Опции (можно настроить по необходимости):
    # firefox_options.add_argument("--headless")  # Для безголового режима
    # firefox_options.add_argument("--no-sandbox")
    # firefox_options.add_argument("--disable-dev-shm-usage")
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
    from urls import BASE_URL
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

def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )

    from data import ORDER_DATA_SETS

@pytest.fixture(params=ORDER_DATA_SETS)
def order_data(request):
    # Фикстура, возвращающая данные для заказа
    return request.param
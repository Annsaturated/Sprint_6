import allure
import pytest
from pages.main_page import MainPage
from pages.base_page import BasePage
from expected_texts import FAQ_EXPECTED_TEXTS
from urls import BASE_URL

@allure.epic("Главная страница")
@allure.feature("FAQ раздел")

class TestFAQ:
    
    @pytest.mark.parametrize(
        "question_index, expected_answer",
        [
            (0, FAQ_EXPECTED_TEXTS[0]),  # Берем значение по ключу 0
            (1, FAQ_EXPECTED_TEXTS[1]),  # Берем значение по ключу 1
            (2, FAQ_EXPECTED_TEXTS[2]),  # Берем значение по ключу 2
            (3, FAQ_EXPECTED_TEXTS[3]),  # Берем значение по ключу 3
            (4, FAQ_EXPECTED_TEXTS[4]),  # Берем значение по ключу 4
            (5, FAQ_EXPECTED_TEXTS[5]),  # Берем значение по ключу 5
            (6, FAQ_EXPECTED_TEXTS[6]),  # Берем значение по ключу 6
            (7, FAQ_EXPECTED_TEXTS[7]),  # Берем значение по ключу 7
        ]
    )
    @allure.story("Проверка FAQ вопросов")
    def test_faq_answer_contains_expected_text(self, driver, question_index, expected_answer):
        #Проверяем, что текст ответа содержит ожидаемый текст.
    
        # Создаем экземпляр страницы
        main_page = MainPage(driver)
        main_page.open()
        
        # Закрываем cookie-баннер
        main_page.close_cookie_banner()
        
        # Кликаем на вопрос
        main_page.click_question(question_index)
        
        # Получаем текст ответа
        actual_answer = main_page.get_answer_text(question_index)
        
        # Проверяем, что текст ответа содержит ожидаемый текст
        assert expected_answer in actual_answer, \
            f"Ожидаемый текст не найден в ответе. " \
            f"Ожидалось: '{expected_answer}'. " \
            f"Получено: '{actual_answer}'"
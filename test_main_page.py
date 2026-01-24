import allure
import pytest
from main_page import MainPage
from data import FAQ_DATA

@allure.epic("Главная страница")
@allure.feature("FAQ раздел")

class TestFAQ:
    
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 1: 'Сколько это стоит? И как оплатить?'")
    def test_faq_question_0_cost_and_payment(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
    
       #проверяем открытие и содержание ответа на первый вопрос
        index = 0
        expected_text = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
    
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 2: 'Хочу сразу несколько самокатов! Так можно?'")
    def test_faq_question_1_multiple_scooters(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

       #Проверяем открытие и содержание второго вопроса
        index = 1
        expected_text = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
       
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 3: 'Как рассчитывается время аренды?'")
    def test_faq_question_2_rental_calculation(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        #Проверяем открытие и содержание третьего вопроса
        index = 2
        expected_text = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
      
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 4: 'Можно ли заказать самокат прямо на сегодня?'")
    def test_faq_question_3_order_for_today(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        # Проверяем открытие и содержание четвертого вопроса
        index = 3
        expected_text = "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
        
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 5: 'Можно ли продлить заказ или вернуть самокат раньше?'")
    def test_faq_question_4_extend_or_return_early(self, driver):
        # Проверяем открытие и содержание пятого вопроса

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        index = 4
        expected_text = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
        
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 6: 'Вы привозите зарядку вместе с самокатом?'")
    def test_faq_question_5_charger_included(self, driver):
        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        #Проверяем открытие и содержание шестого вопроса
        index = 5
        expected_text = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
   
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 7: 'Можно ли отменить заказ?'")
    def test_faq_question_6_cancel_order(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

       #Проверяем открытие и содержание седьмого вопроса
        index = 6
        expected_text = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
  
    @allure.story("Проверка выпадающего списка FAQ")
    @allure.title("Вопрос 8: 'Я жизу за МКАДом, привезёте?'")
    def test_faq_question_7_outside_mkad(self, driver):

        # Сначала закроем cookie-баннер
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        #Проверяем открытие и содержание восьмого вопроса
        index = 7
        expected_text = "Да, обязательно. Всем самокатов! И Москве, и Московской области."
        main_page = MainPage(driver)
        
        with allure.step(f"Нажать на вопрос с индексом {index}"):
            main_page.click_question(index)
        
        with allure.step(f"Проверить, что ответ стал видимым"):
            assert main_page.is_answer_visible(index), f"Ответ для вопроса {index} не отображается"
        
        with allure.step(f"Получить текст ответа"):
            answer_text = main_page.get_answer_text(index)
        
        with allure.step(f"Проверить, что текст ответа содержит ожидаемый текст"):
            assert expected_text in answer_text, \
                f"Ожидаемый текст '{expected_text}' не найден в ответе: '{answer_text}'"
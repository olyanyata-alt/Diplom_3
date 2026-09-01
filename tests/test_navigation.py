import allure

from pages.main_page import MainPage
from urls import Urls


class TestNavigation:

    @allure.title('Переход в раздел "Лента заказов"')
    @allure.description('Проверка перехода с главной страницы в раздел "Лента заказов" по клику на кнопку "Лента заказов"')
    def test_transition_to_orders_feed(self, driver):
        
        main_page = MainPage(driver)

        main_page.open_page(Urls.BASE_URL)
        main_page.click_orders_feed_button()
        main_page.wait_for_url(Urls.ORDERS_FEED_URL)

        assert main_page.get_current_url() == Urls.ORDERS_FEED_URL

    @allure.title('Переход в раздел "Конструктор"')
    @allure.description('Проверка перехода из раздела "Лента заказов" в раздел "Конструктор" по клику на кнопку "Конструктор"')
    def test_transition_to_constructor(self, driver):
        
        main_page = MainPage(driver)

        main_page.open_page(Urls.BASE_URL)
        main_page.click_orders_feed_button()
        main_page.wait_for_url(Urls.ORDERS_FEED_URL)
        main_page.click_constructor_button()

        assert main_page.is_constructor_title_displayed()
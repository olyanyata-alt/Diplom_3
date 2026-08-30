import allure

from pages.main_page import MainPage
from pages.orders_feed_page import OrdersFeedPage


class TestOrdersFeed:

    @allure.title('Увеличение количества выполненных заказов за всё время')
    @allure.description('Проверка увеличения счётчика "Выполнено за всё время" после создания нового заказа')
    def test_completed_all_time_counter_increases(self, authorized_user):
        main_page = MainPage(authorized_user)
        orders_feed_page = OrdersFeedPage(authorized_user)

        main_page.click_orders_feed_button()
        counter_before = orders_feed_page.get_completed_all_time_counter()

        main_page.click_constructor_button()
        main_page.add_ingredients_to_order()
        main_page.click_place_order_button()
        main_page.wait_for_order_number()
        main_page.close_order_modal()

        main_page.click_orders_feed_button()
        orders_feed_page.wait_for_completed_all_time_counter_to_change(counter_before)
        counter_after = orders_feed_page.get_completed_all_time_counter()

        assert counter_after == counter_before + 1

    @allure.title('Увеличение количества выполненных заказов за сегодня')
    @allure.description('Проверка увеличения счётчика "Выполнено за сегодня" после создания нового заказа')
    def test_completed_today_counter_increases(self, authorized_user):
        main_page = MainPage(authorized_user)
        orders_feed_page = OrdersFeedPage(authorized_user)

        main_page.click_orders_feed_button()
        counter_before = orders_feed_page.get_completed_today_counter()

        main_page.click_constructor_button()
        main_page.add_ingredients_to_order()
        main_page.click_place_order_button()
        main_page.wait_for_order_number()
        main_page.close_order_modal()

        main_page.click_orders_feed_button()
        orders_feed_page.wait_for_completed_today_counter_to_change(counter_before)
        counter_after = orders_feed_page.get_completed_today_counter()

        assert counter_after == counter_before + 1

    @allure.title('Отображение созданного заказа в блоке "В работе"')
    @allure.description('Проверка появления номера созданного заказа в блоке "В работе" раздела "Лента заказов"')
    def test_created_order_appears_in_progress(self, authorized_user):
        main_page = MainPage(authorized_user)
        orders_feed_page = OrdersFeedPage(authorized_user)

        main_page.click_orders_feed_button()
        orders_before = orders_feed_page.get_in_progress_orders()

        main_page.click_constructor_button()
        main_page.add_ingredients_to_order()
        main_page.click_place_order_button()
        main_page.wait_for_order_number()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        main_page.click_orders_feed_button()
        orders_feed_page.wait_for_in_progress_orders_to_change(orders_before)

        assert orders_feed_page.is_order_number_in_progress(order_number)

import allure

from pages.base_page import BasePage
from locators.orders_feed_page_locators import OrdersFeedPageLocators


class OrdersFeedPage(BasePage):

    @allure.step('Получаю количество выполненных заказов за всё время')
    def get_completed_all_time_counter(self):
        return int(
            self.find_element_with_wait(OrdersFeedPageLocators.COMPLETED_ALL_TIME_COUNTER).text
        )

    @allure.step('Получаю количество выполненных заказов за сегодня')
    def get_completed_today_counter(self):
        return int(
            self.find_element_with_wait(OrdersFeedPageLocators.COMPLETED_TODAY_COUNTER).text
        )

    @allure.step('Ожидаю изменения количества выполненных заказов за всё время')
    def wait_for_completed_all_time_counter_to_change(self, old_value):
        self.wait_for_text_to_change(
            OrdersFeedPageLocators.COMPLETED_ALL_TIME_COUNTER,str(old_value)
        )

    @allure.step('Ожидаю изменения количества выполненных заказов за сегодня')
    def wait_for_completed_today_counter_to_change(self, old_value):
        self.wait_for_text_to_change(
            OrdersFeedPageLocators.COMPLETED_TODAY_COUNTER,str(old_value)
        )

    @allure.step('Получаю номера заказов в блоке "В работе"')
    def get_in_progress_orders(self):
        return self.find_element_with_wait(OrdersFeedPageLocators.IN_PROGRESS_ORDERS).text


    @allure.step('Ожидаю изменения заказов в блоке "В работе"')
    def wait_for_in_progress_orders_to_change(self, old_text):
        self.wait_for_text_to_change(
            OrdersFeedPageLocators.IN_PROGRESS_ORDERS,old_text
        )

    @allure.step('Проверяю наличие номера заказа в блоке "В работе"')
    def is_order_number_in_progress(self, order_number):
        locator = OrdersFeedPageLocators.order_number_in_progress(order_number)
        return self.find_element_with_wait(locator).is_displayed()


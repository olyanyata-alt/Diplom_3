import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    @allure.step('Кликаю на кнопку "Лента заказов"')
    def click_orders_feed_button(self):
        self.click_element_with_js(MainPageLocators.BUTTON_ORDERS_FEED)

    @allure.step('Кликаю на кнопку "Конструктор"')
    def click_constructor_button(self):
        self.click_element_with_wait(MainPageLocators.BUTTON_CONSTRUCTOR)

    @allure.step('Проверяю отображение заголовка Конструктора "Соберите бургер"')
    def is_constructor_title_displayed(self):
        return self.find_element_with_wait(MainPageLocators.TITLE_CONSTRUCTOR).is_displayed()

    @allure.step('Прокручиваю до ингредиента')
    def scroll_to_ingredient(self, locator):
        self.scroll_to_element(locator)

    @allure.step('Кликаю на ингредиент')
    def click_ingredient(self, locator):
        self.click_element_with_js(locator)


    @allure.step('Проверяю название ингредиента в окне деталей')
    def is_ingredient_name_displayed(self, ingredient_name):
        locator = MainPageLocators.ingredient_name_in_modal(ingredient_name)
        return self.find_element_with_wait(locator).is_displayed()

    @allure.step('Закрываю окно с деталями ингредиента')
    def close_ingredient_modal(self):
        self.click_element_with_wait(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step('Проверяю, что окно с деталями ингредиента закрыто')
    def is_ingredient_modal_closed(self):
        self.wait_for_element_to_disappear(MainPageLocators.MODAL_TITLE)
        return True

    @allure.step('Кликаю на кнопку "Войти в аккаунт"')
    def click_login_to_account_button(self):
        self.click_element_with_js(MainPageLocators.BUTTON_LOGIN_TO_ACCOUNT)

    @allure.step('Ожидаю отображения кнопки "Оформить заказ"')
    def wait_for_place_order_button(self):
        self.find_element_with_wait(MainPageLocators.BUTTON_PLACE_ORDER)

    @allure.step('Добавляю булку в заказ')
    def add_bun_to_order(self):
        self.drag_and_drop_with_js(
            MainPageLocators.BUN_INGREDIENT_CARD,
            MainPageLocators.CONSTRUCTOR_DROP_ZONE
        )

    @allure.step('Получаю значение счётчика булки')
    def get_bun_counter(self):
        return int(
            self.find_element_with_wait(MainPageLocators.BUN_COUNTER).text
        )

    @allure.step('Добавляю ингредиенты в заказ')
    def add_ingredients_to_order(self):
        self.drag_and_drop_with_js(
            MainPageLocators.BUN_INGREDIENT_CARD,
            MainPageLocators.CONSTRUCTOR_DROP_ZONE
        )
        self.drag_and_drop_with_js(
            MainPageLocators.SAUCE_INGREDIENT_CARD,
            MainPageLocators.CONSTRUCTOR_DROP_ZONE
        )
        self.drag_and_drop_with_js(
            MainPageLocators.FILLING_INGREDIENT_CARD,
            MainPageLocators.CONSTRUCTOR_DROP_ZONE
        )

    @allure.step('Нажимаю на кнопку "Оформить заказ"')
    def click_place_order_button(self):
        self.click_element_with_wait(MainPageLocators.BUTTON_PLACE_ORDER)

    @allure.step('Ожидаю получения номера заказа')
    def wait_for_order_number(self):
        self.wait_for_text_to_change(MainPageLocators.ORDER_NUMBER, '9999')

    @allure.step('Получаю номер заказа')
    def get_order_number(self):
        return self.find_element_with_wait(MainPageLocators.ORDER_NUMBER).text

    @allure.step('Закрываю окно оформленного заказа')
    def close_order_modal(self):
        self.click_element_with_js(MainPageLocators.MODAL_CLOSE_BUTTON)


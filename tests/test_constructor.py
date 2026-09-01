import allure

from pages.main_page import MainPage


class TestConstructor:

    @allure.title('Увеличение счётчика ингредиента')
    @allure.description('Проверка увеличения счётчика ингредиента после добавления его в заказ')
    def test_ingredient_counter_increases(self, authorized_user):
        main_page = MainPage(authorized_user)

        counter_before = main_page.get_bun_counter()

        main_page.add_bun_to_order()

        counter_after = main_page.get_bun_counter()

        assert counter_after == counter_before + 2
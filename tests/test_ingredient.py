import allure
import pytest

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from urls import Urls


class TestIngredient:

    @allure.title('Открытие окна с деталями ингредиента')
    @allure.description('Проверка открытия окна с деталями ингредиента при клике на ингредиент')
    
    @pytest.mark.parametrize(
        'ingredient_locator, ingredient_name',
        [
            (
                MainPageLocators.BUN_INGREDIENT,
                'Краторная булка N-200i'
            ),
            (
                MainPageLocators.SAUCE_INGREDIENT,
                'Соус фирменный Space Sauce'
            ),
            (
                MainPageLocators.FILLING_INGREDIENT,
                'Говяжий метеорит (отбивная)'
            )
        ]
    )
    def test_open_ingredient_details(
        self,
        driver,
        ingredient_locator,
        ingredient_name
    ):
        
        main_page = MainPage(driver)

        main_page.open_page(Urls.BASE_URL)
        main_page.scroll_to_ingredient(ingredient_locator)
        main_page.click_ingredient(ingredient_locator)

        assert main_page.is_ingredient_name_displayed(ingredient_name)

    @allure.title('Закрытие окна с деталями ингредиента')
    @allure.description('Проверка закрытия окна с деталями ингредиента по клику на крестик')
    def test_close_ingredient_modal(self, driver):
        
        main_page = MainPage(driver)

        main_page.open_page(Urls.BASE_URL)
        main_page.click_ingredient(MainPageLocators.BUN_INGREDIENT)
        main_page.close_ingredient_modal()

        assert main_page.is_ingredient_modal_closed()


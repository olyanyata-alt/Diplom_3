import allure

from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    @allure.step('Ввожу email')
    def input_email(self, email):
        self.set_text_to_element(LoginPageLocators.EMAIL_INPUT,email)

    @allure.step('Ввожу пароль')
    def input_password(self, password):
        self.set_text_to_element(LoginPageLocators.PASSWORD_INPUT,password)

    @allure.step('Кликаю на кнопку "Войти"')
    def click_login_button(self):
        self.click_element_with_wait(LoginPageLocators.BUTTON_LOGIN)
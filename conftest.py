import pytest

from selenium import webdriver
from urls import Urls
from generators import generate_user_data
from helpers import register_user, delete_user
from pages.main_page import MainPage
from pages.login_page import LoginPage


@pytest.fixture(scope='function', params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    driver.get(Urls.BASE_URL)

    yield driver

    driver.quit()


@pytest.fixture
def authorized_user(driver):
    user = generate_user_data()
    response = register_user(user)

    assert response.status_code == 200, response.text

    access_token = response.json()['accessToken']

    main_page = MainPage(driver)
    login_page = LoginPage(driver)

    driver.get(Urls.BASE_URL)

    main_page.click_login_to_account_button()
    login_page.input_email(user['email'])
    login_page.input_password(user['password'])
    login_page.click_login_button()
    main_page.wait_for_place_order_button()

    yield driver

    delete_user(access_token)

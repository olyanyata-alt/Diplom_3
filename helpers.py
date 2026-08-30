import requests

from urls import Urls


def register_user(user_data):
    response = requests.post(
        f'{Urls.BASE_URL}{Urls.CREATE_USER}',
        json=user_data
    )
    return response


def delete_user(access_token):
    response = requests.delete(
        f'{Urls.BASE_URL}{Urls.DELETE_USER}',
        headers={'Authorization': access_token}
    )

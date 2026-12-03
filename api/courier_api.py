import allure
import requests

from utils.constants import Urls


@allure.step("Зарегистрировать курьера")
def register_courier(payload):
    return requests.post(Urls.BASE_URL + Urls.CREATE_PATH, json=payload)


@allure.step("Авторизовать курьера")
def login_courier(payload):
    return requests.post(Urls.BASE_URL + Urls.LOGIN_PATH, json=payload)


@allure.step("Удалить курьера")
def delete_courier(courier_id):
    return requests.delete(f"{Urls.BASE_URL}{Urls.DELETE_PATH}{courier_id}")
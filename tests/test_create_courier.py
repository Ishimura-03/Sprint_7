import allure
import pytest
import requests

from data import credentials_generator
from utils.constants import RegisterErrorsText, Urls


@allure.step("Зарегистрировать курьера")
def register_courier(payload):
    return requests.post(Urls.BASE_URL + Urls.CREATE_PATH, data=payload)


@allure.step("Авторизовать курьера")
def login_courier(payload):
    return requests.post(Urls.BASE_URL + Urls.LOGIN_PATH, data=payload)


@allure.step("Удалить курьера")
def delete_courier(courier_id):
    return requests.delete(f"{Urls.BASE_URL}{Urls.DELETE_PATH}{courier_id}")


class TestCreateCourier:

    @allure.title('Проверка успешной регистрации курьера')
    def test_create_courier_success(self, new_courier):
        response = register_courier(new_courier)

        assert response.status_code == 201
        assert response.json()["ok"] is True

    @allure.title('Проверка ошибки регистрации уже зарегистрированного курьера')
    def test_error_create_registered_courier(self, new_courier):
        register_courier(new_courier)

        response = register_courier(new_courier)

        assert response.status_code == 409
        assert RegisterErrorsText.CONFLICT in response.json()["message"]

    @allure.title('Проверка ошибки регистрации при отсутствии обязательного поля: {missing_field}')
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_error_create_missing_field(self, missing_field):
        payload = credentials_generator.generate_courier_data()
        del payload[missing_field]

        response = register_courier(payload)

        assert response.status_code == 400
        assert RegisterErrorsText.BAD_REQUEST in response.json()["message"]


class TestDeleteCourier:

    @allure.title('Проверка успешного удаления зарегистрированного курьера')
    def test_delete_registered_courier(self, registered_courier):
        login_response = login_courier(registered_courier)
        courier_id = login_response.json()["id"]

        response = delete_courier(courier_id)

        assert response.status_code == 200
        assert response.json()["ok"] is True
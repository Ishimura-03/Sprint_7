import allure
import pytest

from api.courier_api import delete_courier_by_id, login_courier, register_courier
from generators import generate_courier_data
from utils.constants import RegisterErrorsText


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
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_error_create_missing_field(self, missing_field):
        payload = generate_courier_data()
        del payload[missing_field]

        response = register_courier(payload)

        assert response.status_code == 400
        assert RegisterErrorsText.BAD_REQUEST in response.json()["message"]


class TestDeleteCourier:

    @allure.title('Проверка успешного удаления зарегистрированного курьера')
    def test_delete_registered_courier(self, registered_courier):
        login_response = login_courier(registered_courier)
        courier_id = login_response.json()["id"]

        response = delete_courier_by_id(courier_id)

        assert response.status_code == 200
        assert response.json()["ok"] is True
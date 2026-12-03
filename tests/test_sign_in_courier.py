import allure
import pytest

from api.courier_api import login_courier
from data import credentials_generator
from utils.constants import SignInErrorsText

class TestSignInCourier:

    @allure.title('Проверка успешной авторизации курьера')
    def test_sign_in_courier(self, registered_courier):
        payload = credentials_generator.generate_login_data(
            registered_courier["login"], registered_courier["password"]
        )

        response = login_courier(payload)

        assert response.status_code == 200
        assert response.json()["id"] is not None

    @allure.title('Проверка ошибки авторизации с неверным паролем у зарегистрированного курьера')
    def test_error_sign_in_wrong_password(self, registered_courier):
        payload = credentials_generator.generate_login_data(
            registered_courier["login"], "неверный_пароль"
        )

        response = login_courier(payload)

        assert response.status_code == 404
        assert SignInErrorsText.NOT_FOUND in response.json()["message"]

    @allure.title('Проверка ошибки авторизации с незарегистрированным логином')
    def test_error_sign_in_nonexistent_login(self):
        payload = credentials_generator.generate_login_data(
            credentials_generator.generate_login(), credentials_generator.generate_password()
        )

        response = login_courier(payload)

        assert response.status_code == 404
        assert SignInErrorsText.NOT_FOUND in response.json()["message"]

    @allure.title('Проверка ошибки авторизации без поля: {missing_field}')
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_error_sign_in_missing_field(self, missing_field):
        payload = {
            "login": credentials_generator.generate_login(),
            "password": credentials_generator.generate_password(),
        }
        del payload[missing_field]

        response = login_courier(payload)

        assert response.status_code == 400
        assert SignInErrorsText.BAD_REQUEST in response.json()["message"]
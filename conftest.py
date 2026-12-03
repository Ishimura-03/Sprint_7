import allure
import pytest

from api.courier_api import delete_courier_by_id, login_courier, register_courier
from data import credentials_generator


@pytest.fixture
def new_courier():
    payload = credentials_generator.generate_courier_data()

    yield payload

    with allure.step("Удалить тестового курьера после теста"):
        login_response = login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        if login_response.status_code == 200:
            delete_courier_by_id(login_response.json()["id"])


@pytest.fixture
def registered_courier(new_courier):
    response = register_courier(new_courier)
    assert response.status_code == 201

    yield new_courier
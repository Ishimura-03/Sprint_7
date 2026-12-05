import allure
import pytest

from api.courier_api import delete_courier_by_id, login_courier, register_courier
from api.orders_api import cancel_order, create_order
from generators import generate_courier_data


@pytest.fixture
def order():
    created_tracks = []

    def create(payload):
        response = create_order(payload)
        if response.status_code == 201:
            created_tracks.append(response.json()["track"])
        return response

    yield create

    with allure.step("Отменить созданные заказы после теста"):
        for track in created_tracks:
            cancel_order(track)


@pytest.fixture
def new_courier():
    payload = generate_courier_data()

    yield payload

    with allure.step("Удалить тестового курьера после теста"):
        login_response = login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        if login_response.status_code == 200:
            delete_courier_by_id(login_response.json()["id"])


@pytest.fixture
def registered_courier(new_courier):
    register_courier(new_courier)

    yield new_courier
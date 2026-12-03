import allure
import pytest

from api.orders_api import cancel_order, create_order
from data.order_data import ORDER_BODY
from helpers.order_helpers import copy_order_with


class TestCreateOrder:

    @allure.title('Проверка успешного создания заказа с цветами: {color}')
    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        []
    ])
    def test_create_order(self, color):
        payload = copy_order_with(ORDER_BODY, color=color)

        response = create_order(payload)

        assert response.status_code == 201
        assert response.json()['track'] is not None

        cancel_order(response.json()['track'])
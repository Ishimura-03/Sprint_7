import allure

from api.orders_api import get_orders


class TestListOrders:

    @allure.title('Проверка успешного получения списка заказов')
    def test_get_list_orders(self):
        response = get_orders()

        assert response.status_code == 200
        assert isinstance(response.json()['orders'], list)
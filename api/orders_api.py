import allure
import requests

from utils.constants import Urls


@allure.step("Создать заказ")
def create_order(payload):
    return requests.post(Urls.BASE_URL + Urls.ORDERS_PATH, json=payload)


@allure.step("Отменить заказ по трек-номеру")
def cancel_order(track):
    return requests.put(
        f"{Urls.BASE_URL}{Urls.ORDERS_PATH}/cancel", params={"track": track}
    )


@allure.step("Получить список заказов")
def get_orders():
    return requests.get(Urls.BASE_URL + Urls.ORDERS_PATH)
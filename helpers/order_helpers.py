from copy import deepcopy

from data.order_data import ORDER_BODY


def get_order_data():
    return deepcopy(ORDER_BODY)


def copy_order_with(base, **overrides):
    order = deepcopy(base)
    order.update(overrides)
    return order
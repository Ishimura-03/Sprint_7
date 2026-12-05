import random
import string


def generate_login():
    return "user_" + "".join(random.choices(string.ascii_lowercase, k=8))


def generate_password():
    return "".join(random.choices(string.ascii_letters + string.digits, k=10))


def generate_first_name():
    return "Тест_" + "".join(random.choices(string.ascii_lowercase, k=5))


def generate_courier_data():
    return {
        "login": generate_login(),
        "password": generate_password(),
        "firstName": generate_first_name(),
    }


def generate_login_data(login, password):
    return {"login": login, "password": password}
import requests
from faker import Faker

from utils.constants import Urls


class Credentials:
    def __init__(self, login, password, first_name):
        self.login = login
        self.password = password
        self.first_name = first_name

    def toRegisterMap(self):
        return {
            "login": self.login,
            "password": self.password,
            "firstName": self.first_name
        }

    def toLoginMap(self):
        return {
            "login": self.login,
            "password": self.password
        }

    def toIncorrectRegisterMap(self):
        return {
            "login": self.login,
            "firstName": self.first_name
        }

    @staticmethod
    def registered_user():
        credentials = CredentialsGenerator.generate()
        response = requests.post(
            Urls.BASE_URL + Urls.CREATE_PATH,
            data=credentials.toRegisterMap()
        )
        assert response.status_code == 201, (
            f"Курьер не создался: {response.status_code} {response.text}"
        )
        return credentials


class CredentialsGenerator:
    @staticmethod
    def generate():
        faker = Faker()
        return Credentials(faker.user_name(), faker.password(), faker.first_name())
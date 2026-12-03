class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    CREATE_PATH = "/api/v1/courier"
    LOGIN_PATH = "/api/v1/courier/login"
    DELETE_PATH = "/api/v1/courier/"
    ORDERS_PATH = "/api/v1/orders"


class RegisterErrorsText:
    BAD_REQUEST = "Недостаточно данных для создания учетной записи"
    CONFLICT = "Этот логин уже используется"


class SignInErrorsText:
    BAD_REQUEST = "Недостаточно данных для входа"
    NOT_FOUND = "Учетная запись не найдена"
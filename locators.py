class ApiEndpoints:
    CREATE_USER = "auth/register"
    LOGIN = "auth/login"
    DELETE_USER = "auth/user"
    ORDERS = "orders"
    INGREDIENTS = "ingredients"

class ResponseFields:
    SUCCESS = "success"
    ACCESS_TOKEN = "accessToken"
    REFRESH_TOKEN = "refreshToken"
    USER = "user"
    ORDER = "order"
    MESSAGE = "message"
    DATA = "data"
    
    USER_EMAIL = "email"
    USER_NAME = "name"

class Urls:
    MAIN_URL = "https://stellarburgers.nomoreparties.site/"
    API_URL = f"{MAIN_URL}api/"


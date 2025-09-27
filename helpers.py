import requests
import random
import string
from locators import Urls, ApiEndpoints, ResponseFields
from allure import step

class User:
    @staticmethod
    @step("Создание данных пользователя")
    def create_data_user():
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        return {
            "email": f"test_{random_string}@example.com",
            "password": f"password_{random_string}",
            "name": f"TestUser_{random_string}"
        }

class Helpers:
    @staticmethod
    @step("Регистрация пользователя")
    def register_user(payload):
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.CREATE_USER}", json=payload)

    @staticmethod
    @step("Авторизация пользователя")
    def login_user(login_data):
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.LOGIN}", json=login_data)

    @staticmethod
    @step("Удаление пользователя")
    def delete_user(token):
        return requests.delete(f"{Urls.API_URL}{ApiEndpoints.DELETE_USER}", 
                              headers={'Authorization': token})

    @staticmethod
    @step("Получение списка ингредиентов")
    def get_ingredients():
        response = requests.get(f"{Urls.API_URL}{ApiEndpoints.INGREDIENTS}")
        return response.json()[ResponseFields.DATA]

    @staticmethod
    @step("Создание заказа")
    def create_order(ingredients, token=None):
        order_data = {"ingredients": ingredients}
        headers = {'Authorization': token} if token else {}
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.ORDERS}", 
                           json=order_data, headers=headers)

    @staticmethod
    @step("Создание пользователя и получение токена")
    def create_user_and_get_token():
        payload = User.create_data_user()
        response = requests.post(f"{Urls.API_URL}{ApiEndpoints.CREATE_USER}", json=payload)
        token = response.json()[ResponseFields.ACCESS_TOKEN]
        return response, payload, token

    @staticmethod
    @step("Получение данных для авторизации")
    def get_login_data(user_data):
        login_data = user_data.copy()
        login_data.pop("name", None)
        return login_data

    @staticmethod
    @step("Создание данных для авторизации")
    def create_login_data(user_data):
        return {
            "email": user_data["email"],
            "password": user_data["password"]
        }

    @staticmethod
    @step("Создание невалидных данных для авторизации")
    def create_invalid_login_data():
        return {
            "email": "invalid@example.com", 
            "password": "password123"
        }

    @staticmethod
    @step("Создание пустых данных для авторизации")
    def create_empty_login_data():
        return {
            "email": "", 
            "password": ""
        }

    @staticmethod
    @step("Создание данных для авторизации с неправильным паролем")
    def create_wrong_password_login_data(correct_email):
        return {
            "email": correct_email, 
            "password": "wrong_password"
        }
    @staticmethod
    @step("Получение первых N ингредиентов")
    def get_first_n_ingredients(ingredients, n):
        return [ingredient["_id"] for ingredient in ingredients[:n]]
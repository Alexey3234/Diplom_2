import requests
import random
import string
from locators import Urls, ApiEndpoints, ResponseFields

class User:
    @staticmethod
    def create_data_user():
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        return {
            "email": f"test_{random_string}@example.com",
            "password": f"password_{random_string}",
            "name": f"TestUser_{random_string}"
        }

class Helpers:
    @staticmethod
    def register_user(payload):
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.CREATE_USER}", json=payload)

    @staticmethod
    def login_user(login_data):
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.LOGIN}", json=login_data)

    @staticmethod
    def delete_user(token):
        return requests.delete(f"{Urls.API_URL}{ApiEndpoints.DELETE_USER}", 
                              headers={'Authorization': token})

    @staticmethod
    def get_ingredients():
        response = requests.get(f"{Urls.API_URL}{ApiEndpoints.INGREDIENTS}")
        return response.json()[ResponseFields.DATA]

    @staticmethod
    def create_order(ingredients, token=None):
        order_data = {"ingredients": ingredients}
        headers = {'Authorization': token} if token else {}
        return requests.post(f"{Urls.API_URL}{ApiEndpoints.ORDERS}", 
                           json=order_data, headers=headers)

    @staticmethod
    def create_user_and_get_token():
        payload = User.create_data_user()
        response = requests.post(f"{Urls.API_URL}{ApiEndpoints.CREATE_USER}", json=payload)
        token = response.json()[ResponseFields.ACCESS_TOKEN]
        return response, payload, token

    @staticmethod
    def get_login_data(user_data):
        login_data = user_data.copy()
        login_data.pop("name", None)
        return login_data

    @staticmethod
    def create_login_data(user_data):
        return {
            "email": user_data["email"],
            "password": user_data["password"]
        }
    @staticmethod
    def create_invalid_login_data():
        return {
            "email": "invalid@example.com", 
            "password": "password123"
        }

    @staticmethod
    def create_empty_login_data():
        return {
            "email": "", 
            "password": ""
        }

    @staticmethod
    def create_wrong_password_login_data(correct_email):
        return {
            "email": correct_email, 
            "password": "wrong_password"
        }
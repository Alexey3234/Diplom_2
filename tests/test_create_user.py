import allure
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from helpers import Helpers
from locators import ResponseFields

class TestCreateUser:
    @allure.title("Создание пользователя возвращает статус 200")
    @allure.step("Проверка статус кода при создании пользователя")
    def test_create_user_returns_success_status(self, create_user):
        response, payload, login_data, token = create_user
        assert response.status_code == 200

    @allure.title("Создание пользователя возвращает success: true")
    @allure.step("Проверка флага success при создании пользователя")
    def test_create_user_returns_success_flag(self, create_user):
        response, payload, login_data, token = create_user
        assert response.json()[ResponseFields.SUCCESS] == True

    @allure.title("Создание пользователя возвращает access token")
    @allure.step("Проверка наличия access token в ответе")
    def test_create_user_returns_access_token(self, create_user):
        response, payload, login_data, token = create_user
        assert ResponseFields.ACCESS_TOKEN in response.json()

    @allure.title("Создание дубликата пользователя возвращает статус 403")
    @allure.step("Проверка ошибки при создании дубликата пользователя")
    def test_create_duplicate_user_returns_error_status(self, create_user):
        response, payload, login_data, token = create_user
        second_response = Helpers.register_user(payload)
        assert second_response.status_code == 403

    @allure.title("Создание дубликата пользователя возвращает success: false")
    @allure.step("Проверка флага success при создании дубликата")
    def test_create_duplicate_user_returns_error_flag(self, create_user):
        response, payload, login_data, token = create_user
        second_response = Helpers.register_user(payload)
        assert second_response.json()[ResponseFields.SUCCESS] == False
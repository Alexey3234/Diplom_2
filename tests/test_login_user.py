import allure
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from helpers import Helpers
from locators import ResponseFields

class TestLoginUser:
    @allure.title("Логин с валидными credentials возвращает статус 200")
    @allure.step("Проверка успешного логина")
    def test_login_with_valid_credentials_returns_success_status(self, registered_user):
        login_data = Helpers.create_login_data(registered_user)
        login_response = Helpers.login_user(login_data)
        assert login_response.status_code == 200

    @allure.title("Логин с валидными credentials возвращает success: true")
    @allure.step("Проверка флага success при успешном логине")
    def test_login_with_valid_credentials_returns_success_flag(self, registered_user):
        login_data = Helpers.create_login_data(registered_user)
        login_response = Helpers.login_user(login_data)
        assert login_response.json()[ResponseFields.SUCCESS] == True

    @allure.title("Логин с валидными credentials возвращает access token")
    @allure.step("Проверка наличия access token при логине")
    def test_login_with_valid_credentials_returns_access_token(self, registered_user):
        login_data = Helpers.create_login_data(registered_user)
        login_response = Helpers.login_user(login_data)
        assert ResponseFields.ACCESS_TOKEN in login_response.json()

    @allure.title("Логин с неверным email возвращает статус 401")
    @allure.step("Проверка ошибки при неверном email")
    def test_login_with_invalid_email_returns_error_status(self):
        invalid_login_data = Helpers.create_invalid_login_data()
        response = Helpers.login_user(invalid_login_data)
        assert response.status_code == 401

    @allure.title("Логин с неверным email возвращает success: false")
    @allure.step("Проверка флага success при неверном email")
    def test_login_with_invalid_email_returns_error_flag(self):
        invalid_login_data = Helpers.create_invalid_login_data()
        response = Helpers.login_user(invalid_login_data)
        assert response.json()[ResponseFields.SUCCESS] == False

    @allure.title("Логин с неверным password возвращает статус 401")
    @allure.step("Проверка ошибки при неверном пароле")
    def test_login_with_invalid_password_returns_error_status(self, registered_user):
        wrong_password_login_data = Helpers.create_wrong_password_login_data(registered_user["email"])
        login_response = Helpers.login_user(wrong_password_login_data)
        assert login_response.status_code == 401

    @allure.title("Логин с неверным password возвращает success: false")
    @allure.step("Проверка флага success при неверном пароле")
    def test_login_with_invalid_password_returns_error_flag(self, registered_user):
        wrong_password_login_data = Helpers.create_wrong_password_login_data(registered_user["email"])
        login_response = Helpers.login_user(wrong_password_login_data)
        assert login_response.json()[ResponseFields.SUCCESS] == False

    @allure.title("Логин с пустыми credentials возвращает статус 401")
    @allure.step("Проверка ошибки при пустых credentials")
    def test_login_with_empty_credentials_returns_error_status(self):
        empty_login_data = Helpers.create_empty_login_data()
        response = Helpers.login_user(empty_login_data)
        assert response.status_code == 401

    @allure.title("Логин с пустыми credentials возвращает success: false")
    @allure.step("Проверка флага success при пустых credentials")
    def test_login_with_empty_credentials_returns_error_flag(self):
        empty_login_data = Helpers.create_empty_login_data()
        response = Helpers.login_user(empty_login_data)
        assert response.json()[ResponseFields.SUCCESS] == False
import allure
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from helpers import Helpers
from locators import ResponseFields

class TestLoginUser:
    @allure.title("Логин с валидными credentials")
    @allure.step("Проверка успешного логина")
    def test_login_with_valid_credentials(self, registered_user):
        login_data = Helpers.create_login_data(registered_user)
        login_response = Helpers.login_user(login_data)
        
        assert login_response.status_code == 200
        assert login_response.json()[ResponseFields.SUCCESS] == True
        assert ResponseFields.ACCESS_TOKEN in login_response.json()
        assert ResponseFields.REFRESH_TOKEN in login_response.json()
        assert ResponseFields.USER in login_response.json()

    @allure.title("Логин с неверным email")
    @allure.step("Проверка ошибки при неверном email")
    def test_login_with_invalid_email(self):
        invalid_login_data = Helpers.create_invalid_login_data()
        response = Helpers.login_user(invalid_login_data)
        
        assert response.status_code == 401
        assert response.json()[ResponseFields.SUCCESS] == False
        assert ResponseFields.MESSAGE in response.json()

    @allure.title("Логин с неверным password")
    @allure.step("Проверка ошибки при неверном пароле")
    def test_login_with_invalid_password(self, registered_user):
        wrong_password_login_data = Helpers.create_wrong_password_login_data(registered_user["email"])
        login_response = Helpers.login_user(wrong_password_login_data)
        
        assert login_response.status_code == 401
        assert login_response.json()[ResponseFields.SUCCESS] == False
        assert ResponseFields.MESSAGE in login_response.json()

    @allure.title("Логин с пустыми credentials")
    @allure.step("Проверка ошибки при пустых credentials")
    def test_login_with_empty_credentials(self):
        empty_login_data = Helpers.create_empty_login_data()
        response = Helpers.login_user(empty_login_data)
        
        assert response.status_code == 401
        assert response.json()[ResponseFields.SUCCESS] == False
        assert ResponseFields.MESSAGE in response.json()
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from helpers import Helpers, User

@pytest.fixture(scope="function")
def create_user():
    """Фикстура для создания пользователя"""
    payload = User.create_data_user()
    login_data = Helpers.get_login_data(payload)
    response = Helpers.register_user(payload)
    token = response.json()["accessToken"]
    yield response, payload, login_data, token
    Helpers.delete_user(token)

@pytest.fixture(scope="class")
def registered_user():
    """Фикстура для зарегистрированного пользователя"""
    payload = User.create_data_user()
    response = Helpers.register_user(payload)
    yield payload
    token = response.json()["accessToken"]
    Helpers.delete_user(token)
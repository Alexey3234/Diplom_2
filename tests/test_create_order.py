import allure
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from helpers import Helpers
from locators import ResponseFields

class TestCreateOrder:
    @allure.title("Создание заказа с валидными ингредиентами и авторизацией")
    @allure.step("Проверка создания заказа с авторизацией")
    def test_create_order_with_valid_ingredients_and_auth(self, create_user):
        response, payload, login_data, token = create_user
        ingredients = Helpers.get_ingredients()
        valid_ingredients = [ingredient["_id"] for ingredient in ingredients[:2]]
        order_response = Helpers.create_order(valid_ingredients, token)
        assert order_response.status_code == 200
        assert order_response.json()[ResponseFields.SUCCESS] == True

    @allure.title("Создание заказа с валидными ингредиентами без авторизации")
    @allure.step("Проверка создания заказа без авторизации")
    def test_create_order_with_valid_ingredients_without_auth(self):
        ingredients = Helpers.get_ingredients()
        valid_ingredients = [ingredient["_id"] for ingredient in ingredients[:2]]
        order_response = Helpers.create_order(valid_ingredients)
        assert order_response.status_code == 200
        assert order_response.json()[ResponseFields.SUCCESS] == True

    @allure.title("Создание заказа с пустым списком ингредиентов")
    @allure.step("Проверка ошибки при пустом списке ингредиентов")
    def test_create_order_with_empty_ingredients_list(self, create_user):
        response, payload, login_data, token = create_user
        order_response = Helpers.create_order([], token)
        assert order_response.status_code == 400
        assert order_response.json()[ResponseFields.SUCCESS] == False

    @allure.title("Создание заказа с неверным форматом хеша ингредиентов")
    @allure.step("Проверка ошибки при неверном формате хеша")
    def test_create_order_with_invalid_ingredients_hash_format(self, create_user):
        response, payload, login_data, token = create_user
        invalid_ingredients = ["invalid_hash_1", "invalid_hash_2"]
        order_response = Helpers.create_order(invalid_ingredients, token)
        assert order_response.status_code == 500

    @allure.title("Создание заказа с несуществующим ID ингредиента")
    @allure.step("Проверка ошибки при несуществующем ID ингредиента")
    def test_create_order_with_nonexistent_ingredient_id(self, create_user):
        response, payload, login_data, token = create_user
        nonexistent_ingredients = ["60d3b41abdacab0026a733c7"]
        order_response = Helpers.create_order(nonexistent_ingredients, token)
        assert order_response.status_code == 400
        assert order_response.json()[ResponseFields.SUCCESS] == False
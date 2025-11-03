import pytest
import allure

from methods.order_methods import OrderMethods
from data import Message, TestData
from helper import get_user_access_token


@allure.feature('Создание заказа')
class TestOrderCreation:

    @allure.title('Создание заказа с авторизацией и ингредиентами')
    def test_create_order_with_auth_and_ingredients_success(self, create_and_delete_user, get_available_ingredients):
        user_data = create_and_delete_user

        with allure.step('Авторизоваться под пользователем'):
            access_token = get_user_access_token(user_data)

        with allure.step('Создать заказ с ингредиентами'):
            response = OrderMethods.create_order(get_available_ingredients, access_token)

        with allure.step('Проверить, что статус-код 200 и заказ создан'):
            assert response.status_code == 200
            assert response.json()["success"] == True
            assert "order" in response.json()
            assert "number" in response.json()["order"]

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth(self, get_available_ingredients):
        with allure.step('Создать заказ без токена авторизации'):
            response = OrderMethods.create_order(get_available_ingredients)

        with allure.step('Проверить, что заказ создается (согласно документации)'):
            # Согласно документации, заказ создается, но пользователь перенаправляется на логин
            assert response.status_code == 200
            assert response.json()["success"] == True

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_error(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Авторизоваться под пользователем'):
            access_token = get_user_access_token(user_data)

        with allure.step('Создать заказ без ингредиентов'):
            response = OrderMethods.create_order([], access_token)

        with allure.step('Проверить, что статус-код 400 и ошибка отсутствия ингредиентов'):
            assert response.status_code == 400
            assert response.json() == Message.NO_INGREDIENTS

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_hash_error(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Авторизоваться под пользователем'):
            access_token = get_user_access_token(user_data)

        with allure.step('Создать заказ с невалидным хешем ингредиента'):
            response = OrderMethods.create_order(TestData.INVALID_INGREDIENT_HASH, access_token)

        with allure.step('Проверить, что статус-код 500 (внутренняя ошибка сервера)'):
            assert response.status_code == 500
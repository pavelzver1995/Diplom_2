import pytest
import allure

from methods.auth_methods import AuthMethods
from data import Message, TestData


@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user_success(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Отправить POST-запрос на авторизацию пользователя'):
            response = AuthMethods.login_user(user_data["email"], user_data["password"])

        with allure.step('Проверить, что статус-код 200 и авторизация успешна'):
            assert response.status_code == 200
            assert response.json()["success"] == True
            assert response.json()["user"]["email"] == user_data["email"]
            assert response.json()["user"]["name"] == user_data["name"]
            assert "accessToken" in response.json()

    @allure.title('Вход с неверным логином')
    def test_login_invalid_email_error(self):
        with allure.step('Отправить запрос с неверным email'):
            response = AuthMethods.login_user(TestData.NONEXISTENT_EMAIL, "anypassword")

        with allure.step('Проверить, что статус-код 401 и ошибка авторизации'):
            assert response.status_code == 401
            assert response.json() == Message.LOGIN_FAILED

    @allure.title('Вход с неверным паролем')
    def test_login_invalid_password_error(self, create_and_delete_user):
        user_data = create_and_delete_user

        with allure.step('Отправить запрос с неверным паролем'):
            response = AuthMethods.login_user(user_data["email"], TestData.NONEXISTENT_PASSWORD)

        with allure.step('Проверить, что статус-код 401 и ошибка авторизации'):
            assert response.status_code == 401
            assert response.json() == Message.LOGIN_FAILED
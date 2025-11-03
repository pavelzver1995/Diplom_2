import pytest
import allure

from methods.auth_methods import AuthMethods
from data import Message
from generators import generate_user_data


@allure.feature('Создание пользователя')
class TestCreateUser:
    
    @allure.title('Создать уникального пользователя')
    def test_create_unique_user_success(self):
        with allure.step('Сгенерировать валидные данные пользователя'):
            user_data = generate_user_data()

        with allure.step('Отправить POST-запрос на регистрацию'):
            response = AuthMethods.register_user(user_data)

        with allure.step('Проверить, что статус-код 200 и пользователь создан'):
            assert response.status_code == 200
            assert response.json()["success"] == True
            assert response.json()["user"]["email"] == user_data["email"]
            assert response.json()["user"]["name"] == user_data["name"]
            assert "accessToken" in response.json()

        with allure.step('Удалить созданного пользователя'):
            access_token = response.json()["accessToken"]
            AuthMethods.delete_user(access_token)

    @allure.title('Создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_error(self, create_and_delete_user):
        with allure.step('Получить данные существующего пользователя'):
            existing_user = create_and_delete_user

        with allure.step('Попытаться создать пользователя с такими же данными'):
            response = AuthMethods.register_user(existing_user)

        with allure.step('Проверить, что статус 403 и ошибка "User already exists"'):
            assert response.status_code == 403
            assert response.json() == Message.USER_EXISTS

    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    @allure.title('Создать пользователя без обязательного поля: {missing_field}')
    def test_create_user_missing_field_error(self, missing_field):
        with allure.step('Сгенерировать данные и удалить одно обязательное поле'):
            user_data = generate_user_data()
            user_data.pop(missing_field)

        with allure.step('Отправить POST-запрос на регистрацию'):
            response = AuthMethods.register_user(user_data)

        with allure.step('Проверить, что статус 403 и ошибка о обязательных полях'):
            assert response.status_code == 403
            assert response.json() == Message.MISSING_FIELDS
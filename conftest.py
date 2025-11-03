import pytest
import requests
from generators import generate_user_data
from methods.auth_methods import AuthMethods
from urls import URL


@pytest.fixture(scope="function")
def create_and_delete_user():
    """Создает пользователя для теста и удаляет его после выполнения"""
    user_data = generate_user_data()
    
    # Регистрируем пользователя
    register_response = AuthMethods.register_user(user_data)
    assert register_response.status_code == 200, f"Не удалось создать пользователя: {register_response.text}"
    
    yield user_data

    # Удаляем пользователя после теста
    login_response = AuthMethods.login_user(user_data["email"], user_data["password"])
    if login_response.status_code == 200:
        access_token = login_response.json()["accessToken"]
        AuthMethods.delete_user(access_token)


@pytest.fixture(scope="session")
def get_available_ingredients():
    """Получает список доступных ингредиентов с сервера"""
    response = requests.get(URL.INGREDIENTS_URL)
    assert response.status_code == 200, "Не удалось получить ингредиенты"
    data = response.json()
    assert data["success"] == True, "Запрос ингредиентов не успешен"
    
    # Берем первые 2 валидных ингредиента
    valid_ingredients = [ingredient["_id"] for ingredient in data["data"][:2] if "_id" in ingredient]
    assert len(valid_ingredients) >= 2, "Не найдено достаточно валидных ингредиентов"
    
    return valid_ingredients
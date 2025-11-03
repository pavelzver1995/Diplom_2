from methods.auth_methods import AuthMethods


def get_user_access_token(user_data):
    """Получает access token для пользователя"""
    login_response = AuthMethods.login_user(user_data["email"], user_data["password"])
    assert login_response.status_code == 200, "Не удалось авторизовать пользователя"
    return login_response.json()["accessToken"]
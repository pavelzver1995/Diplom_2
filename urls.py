class URL:
    BASE_URL = 'https://stellarburgers.education-services.ru'

    # Эндпоинты для тестирования (только те, что указаны в задании)
    REGISTER_USER_URL = f'{BASE_URL}/api/auth/register'  # Создание пользователя
    LOGIN_USER_URL = f'{BASE_URL}/api/auth/login'        # Авторизация пользователя  
    USER_URL = f'{BASE_URL}/api/auth/user'               # Удаление пользователя
    INGREDIENTS_URL = f'{BASE_URL}/api/ingredients'      # Получение ингредиентов
    ORDERS_URL = f'{BASE_URL}/api/orders'                # Создание заказа
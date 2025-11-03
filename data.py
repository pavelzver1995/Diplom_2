class Message:
    USER_EXISTS = {
        "success": False,
        "message": "User already exists"
    }

    MISSING_FIELDS = {
        "success": False,
        "message": "Email, password and name are required fields"
    }

    LOGIN_FAILED = {
        "success": False,
        "message": "email or password are incorrect"
    }

    NO_INGREDIENTS = {
        "success": False,
        "message": "Ingredient ids must be provided"
    }


class TestData:
    NONEXISTENT_EMAIL = 'nonexistent_user_12345@example.com'
    NONEXISTENT_PASSWORD = 'invalid_password_12345'
    INVALID_INGREDIENT_HASH = ["invalid_ingredient_hash_12345"]
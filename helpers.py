import random
import string


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))


def generate_user_data():
    random_part = generate_random_string()
    return {
        "email": f"test_{random_part}@yandex.ru",
        "password": generate_random_string(12),
        "name": f"User_{random_part}"
    }


def get_login_data(user_data):
    return {
        "email": user_data["email"],
        "password": user_data["password"]
    }
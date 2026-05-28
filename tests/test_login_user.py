import allure
import pytest
import requests

from data import UserMessages
from helpers import get_login_data
from urls import Urls
from helpers import generate_random_string


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, user):
        user_data, _ = user
        login_data = get_login_data(user_data)

        with allure.step("Отправить запрос на логин"):
            response = requests.post(Urls.LOGIN_USER, json=login_data)

        response_json = response.json()

        assert response.status_code == 200
        assert response_json["success"] is True
        assert "accessToken" in response_json
        assert "refreshToken" in response_json


    @allure.title("Нельзя войти с неверным логином или паролем")
    def test_login_with_wrong_credentials_error(self):
        payload = {
            "email": f"{generate_random_string()}@yandex.ru",
            "password": generate_random_string(12)
        }

        with allure.step("Отправить запрос с неверными данными"):
            response = requests.post(Urls.LOGIN_USER, json=payload)

        response_json = response.json()

        assert response.status_code == 401
        assert response_json["success"] is False
        assert response_json["message"] == UserMessages.INCORRECT_LOGIN_OR_PASSWORD
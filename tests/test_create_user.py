import allure
import pytest
import requests

from data import UserMessages
from helpers import generate_user_data
from urls import Urls


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self):
        user_data = generate_user_data()

        with allure.step("Отправить запрос на создание пользователя"):
            response = requests.post(Urls.REGISTER_USER, json=user_data)

        response_json = response.json()

        assert response.status_code == 200
        assert response_json["success"] is True
        assert "accessToken" in response_json
        assert "refreshToken" in response_json

        with allure.step("Удалить созданного пользователя"):
            requests.delete(
                Urls.USER_INFO,
                headers={"Authorization": response_json["accessToken"]}
            )


    @allure.title("Нельзя создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_error(self, user):
        user_data, _ = user

        with allure.step("Повторно отправить запрос на создание того же пользователя"):
            response = requests.post(Urls.REGISTER_USER, json=user_data)

        response_json = response.json()

        assert response.status_code == 403
        assert response_json["success"] is False
        assert response_json["message"] == UserMessages.USER_ALREADY_EXISTS


    @allure.title("Нельзя создать пользователя без обязательного поля")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_without_required_field_error(self, field):
        user_data = generate_user_data()
        user_data.pop(field)

        with allure.step(f"Отправить запрос без поля {field}"):
            response = requests.post(Urls.REGISTER_USER, json=user_data)

        response_json = response.json()

        assert response.status_code == 403
        assert response_json["success"] is False
        assert response_json["message"] == UserMessages.REQUIRED_FIELDS
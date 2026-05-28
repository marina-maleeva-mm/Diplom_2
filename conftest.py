import allure
import pytest
import requests

from helpers import generate_user_data
from urls import Urls


@pytest.fixture
def user():
    user_data = generate_user_data()

    with allure.step("Создать пользователя"):
        response = requests.post(Urls.REGISTER_USER, json=user_data)

    access_token = response.json()["accessToken"]

    yield user_data, access_token

    with allure.step("Удалить пользователя"):
        requests.delete(
            Urls.USER_INFO,
            headers={"Authorization": access_token}
        )


@pytest.fixture
def ingredient_ids():
    with allure.step("Получить список ингредиентов"):
        response = requests.get(Urls.INGREDIENTS)

    ingredients = response.json()["data"]

    return [ingredients[0]["_id"], ingredients[1]["_id"]]
import allure
import requests

from data import OrderMessages
from urls import Urls


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth_success(self, user, ingredient_ids):
        _, access_token = user
        payload = {"ingredients": ingredient_ids}

        with allure.step("Отправить запрос на создание заказа с авторизацией"):
            response = requests.post(
                Urls.ORDERS,
                json=payload,
                headers={"Authorization": access_token}
            )

        response_json = response.json()

        assert response.status_code == 200
        assert response_json["success"] is True
        assert "order" in response_json


    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth_success(self, ingredient_ids):
        payload = {"ingredients": ingredient_ids}

        with allure.step("Отправить запрос на создание заказа без авторизации"):
            response = requests.post(Urls.ORDERS, json=payload)

        response_json = response.json()

        assert response.status_code == 200
        assert response_json["success"] is True
        assert "order" in response_json


    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients_success(self, ingredient_ids):
        payload = {"ingredients": ingredient_ids}

        with allure.step("Отправить запрос с ингредиентами"):
            response = requests.post(Urls.ORDERS, json=payload)

        response_json = response.json()

        assert response.status_code == 200
        assert response_json["success"] is True
        assert "order" in response_json


    @allure.title("Нельзя создать заказ без ингредиентов")
    def test_create_order_without_ingredients_error(self):
        payload = {"ingredients": []}

        with allure.step("Отправить запрос без ингредиентов"):
            response = requests.post(Urls.ORDERS, json=payload)

        response_json = response.json()

        assert response.status_code == 400
        assert response_json["success"] is False
        assert response_json["message"] == OrderMessages.INGREDIENTS_REQUIRED


    @allure.title("Нельзя создать заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_error(self):
        payload = {"ingredients": ["invalid_hash"]}

        with allure.step("Отправить запрос с неверным хешем ингредиента"):
            response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 500
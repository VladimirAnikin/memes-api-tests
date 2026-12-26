import allure
import requests
from endpoints.endpoint import Endpoint


class Authorize(Endpoint):
    @allure.step("Получить токен авторизации")
    def get_token(self, payload=None):
        self.response = requests.post(f"{self.base_url}/authorize", json=payload)
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    @allure.step("Проверить статус токена по GET /authorize/<token>")
    def get_token_status(self, token):
        self.response = requests.get(f"{self.base_url}/authorize/{token}")
        return self.response

    def check_token_is_alive(self, token):
        self.get_token_status(token)
        return self.response.status_code == 200

    @allure.step("Проверить, что токен и имя пользователя присутствуют в ответе")
    def check_token_response_is_valid(self, expected_name):
        assert "token" in self.json and self.json["token"]
        assert self.json["user"] == expected_name

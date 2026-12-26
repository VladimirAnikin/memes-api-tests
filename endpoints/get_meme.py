import allure
import requests
from endpoints.endpoint import Endpoint


class GetMeme(Endpoint):
    @allure.step("Получить список всех мемов")
    def get_all_memes(self, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.get(
            f"{self.base_url}/meme", headers=headers, timeout=30
        )
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    @allure.step("Получить мем по ID")
    def get_meme_by_id(self, meme_id, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.get(
            f"{self.base_url}/meme/{meme_id}", headers=headers, timeout=30
        )
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

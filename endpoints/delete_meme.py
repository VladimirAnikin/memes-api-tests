import allure
import requests
from endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step("Удалить мем по ID")
    def delete_meme_by_id(self, meme_id, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.delete(
            f"{self.base_url}/meme/{meme_id}", headers=headers
        )
        return self.response

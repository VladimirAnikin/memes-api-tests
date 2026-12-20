import requests
from endpoints.endpoint import Endpoint


class GetMeme(Endpoint):
    def get_meme_by_id(self, meme_id, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.get(f"{self.base_url}/meme/{meme_id}", headers=headers)
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    def check_meme_id_is(self, expected_id):
        assert self.json["id"] == expected_id

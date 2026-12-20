import requests
from endpoints.endpoint import Endpoint


class UpdateMeme(Endpoint):
    def update_meme(self, meme_id, payload, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.put(
            f"{self.base_url}/meme/{meme_id}", json=payload, headers=headers
        )
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    def check_updated_text_is(self, expected_text):
        assert self.json["text"] == expected_text

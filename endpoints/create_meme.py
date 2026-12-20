import requests
from endpoints.endpoint import Endpoint


class CreateMeme(Endpoint):
    meme_id = None

    def create_new_meme(self, payload, token):
        headers = {"Authorization": token} if token else {}
        self.response = requests.post(
            f"{self.base_url}/meme", json=payload, headers=headers
        )
        if self.response.status_code == 200:
            self.json = self.response.json()
            self.meme_id = self.json.get("id")
        return self.response

    def check_meme_data_matches(self, expected_payload):
        assert self.json["text"] == expected_payload["text"]
        assert self.json["url"] == expected_payload["url"]
        assert self.json["tags"] == expected_payload["tags"]
        assert self.json["info"] == expected_payload["info"]

import requests
from endpoints.endpoint import Endpoint


class Authorize(Endpoint):
    def get_token(self, name="qa_student"):
        self.response = requests.post(f"{self.base_url}/authorize", json={"name": name})
        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response

    def check_token_is_alive(self, token):
        self.response = requests.get(f"{self.base_url}/authorize/{token}")
        return self.response.status_code == 200

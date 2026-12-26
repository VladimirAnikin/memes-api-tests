import allure


class Endpoint:
    base_url = "http://" + "memesapi.course." + "qa-practice.com"
    response = None
    json = None

    @allure.step("Проверить, что код ответа равен 200")
    def check_that_status_is_200(self):
        assert self.response.status_code == 200, (
            f"Ожидался статус 200, но получен {self.response.status_code}"
        )

    @allure.step("Проверить, что код ответа равен 400")
    def check_that_status_is_400(self):
        assert self.response.status_code == 400, (
            f"Ожидался статус 400, но получен {self.response.status_code}"
        )

    @allure.step("Проверить, что код ответа равен 401")
    def check_that_status_is_401(self):
        assert self.response.status_code == 401, (
            f"Ожидался статус 401, но получен {self.response.status_code}"
        )

    @allure.step("Проверить, что код ответа равен 404")
    def check_that_status_is_404(self):
        assert self.response.status_code == 404, (
            f"Ожидался статус 404, но получен {self.response.status_code}"
        )

    @allure.step("Проверить, что все данные мема в ответе совпадают с ожидаемыми")
    def check_meme_data_matches(self, expected_payload):
        assert self.json["text"] == expected_payload["text"]
        assert self.json["url"] == expected_payload["url"]
        assert self.json["tags"] == expected_payload["tags"]
        assert self.json["info"] == expected_payload["info"]

    @allure.step("Проверить, что ID мема в ответе совпадает с ожидаемым")
    def check_meme_id_is(self, expected_id):
        assert str(self.json["id"]) == str(expected_id)

    @allure.step("Проверить, что тело ответа не пустое")
    def check_response_is_not_empty(self):
        assert self.json, "Тело ответа пустое"

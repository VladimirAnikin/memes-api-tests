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

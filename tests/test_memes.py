import allure
import pytest


@allure.feature("Memes")
@allure.story("Create meme")
@allure.title("Создание нового мема")
def test_create_meme_success(create_meme_endpoint, delete_meme_endpoint, auth_token):
    body = {
        "text": "Когда тесты прошли с первого раза",
        "url": "https://example.com",
        "tags": ["qa", "win"],
        "info": {"mood": "happy", "year": 2026},
    }
    create_meme_endpoint.create_new_meme(body, auth_token)
    create_meme_endpoint.check_that_status_is_200()
    create_meme_endpoint.check_meme_data_matches(body)
    delete_meme_endpoint.delete_meme_by_id(create_meme_endpoint.meme_id, auth_token)


@allure.feature("Memes")
@allure.story("Create meme")
@allure.title("Создание мема с невалидными данными: {invalid_payload}")
@pytest.mark.parametrize(
    "invalid_payload",
    [
        {"url": "https://example.com", "tags": ["a"], "info": {}},
        {"text": 12345, "url": "https://example.com", "tags": ["a"], "info": {}},
        {"text": "Мем", "url": "https://example.com", "tags": "not_a_list", "info": {}},
        {"text": "Мем", "url": "https://example.com", "tags": [], "info": "not_a_dict"},
    ],
)
def test_create_meme_with_invalid_data(
    create_meme_endpoint, auth_token, invalid_payload
):
    create_meme_endpoint.create_new_meme(invalid_payload, auth_token)
    create_meme_endpoint.check_that_status_is_400()


@allure.feature("Memes")
@allure.story("Create meme")
@allure.title("Создание мема без токена авторизации")
def test_create_meme_without_auth(create_meme_endpoint):
    body = {
        "text": "Мем без токена",
        "url": "https://example.com",
        "tags": ["test"],
        "info": {"a": 1},
    }
    create_meme_endpoint.create_new_meme(body, token=None)
    create_meme_endpoint.check_that_status_is_401()


@allure.feature("Memes")
@allure.story("Get meme")
@allure.title("Получение мема по его ID")
def test_get_single_meme(get_meme_endpoint, auth_token, new_meme_id):
    get_meme_endpoint.get_meme_by_id(new_meme_id, auth_token)
    get_meme_endpoint.check_that_status_is_200()
    get_meme_endpoint.check_meme_id_is(new_meme_id)


@allure.feature("Memes")
@allure.story("Update meme")
@allure.title("Обновление мема по его ID")
def test_update_meme(update_meme_endpoint, auth_token, new_meme_id):
    updated_body = {
        "id": new_meme_id,
        "text": "Обновленный текст мема",
        "url": "https://example.com",
        "tags": ["updated"],
        "info": {"version": 2},
    }
    update_meme_endpoint.update_meme(new_meme_id, updated_body, auth_token)
    update_meme_endpoint.check_that_status_is_200()
    update_meme_endpoint.check_updated_text_is("Обновленный текст мема")


@allure.feature("Memes")
@allure.story("Delete meme")
@allure.title("Удаление мема по его ID")
def test_delete_meme(delete_meme_endpoint, get_meme_endpoint, auth_token, new_meme_id):
    delete_meme_endpoint.delete_meme_by_id(new_meme_id, auth_token)
    delete_meme_endpoint.check_that_status_is_200()

    get_meme_endpoint.get_meme_by_id(new_meme_id, auth_token)
    get_meme_endpoint.check_that_status_is_404()

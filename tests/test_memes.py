import allure
import pytest

NON_EXISTENT_ID = 999999999


# --- ТЕСТЫ НА АВТОРИЗАЦИЮ ---


@allure.feature("Authorization")
@allure.story("Create token")
@allure.title("Успешное получение токена авторизации")
def test_authorize_success(authorize_endpoint):
    authorize_endpoint.get_token(payload={"name": "test_user_auth"})
    authorize_endpoint.check_that_status_is_200()
    authorize_endpoint.check_token_response_is_valid("test_user_auth")


@allure.feature("Authorization")
@allure.story("Create token")
@allure.title("Авторизация с невалидными данными: {invalid_payload}")
@pytest.mark.parametrize(
    "invalid_payload", [{}, {"name": 12345}, {"wrong_field": "user"}]
)
def test_authorize_invalid_data(authorize_endpoint, invalid_payload):
    authorize_endpoint.get_token(payload=invalid_payload)
    authorize_endpoint.check_that_status_is_400()


@allure.feature("Authorization")
@allure.story("Check token")
@allure.title("Проверка действующего токена")
def test_check_alive_token(authorize_endpoint, auth_token):
    authorize_endpoint.get_token_status(auth_token)
    authorize_endpoint.check_that_status_is_200()


@allure.feature("Authorization")
@allure.story("Check token")
@allure.title("Проверка несуществующего токена")
def test_check_non_existent_token(authorize_endpoint):
    authorize_endpoint.get_token_status("invalid_non_existent_token_123")
    authorize_endpoint.check_that_status_is_404()


# --- ПОЗИТИВНЫЕ ТЕСТЫ НА МЕМЫ ---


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
@allure.story("Get meme")
@allure.title("Получение списка всех мемов")
def test_get_all_memes(get_meme_endpoint, auth_token):
    get_meme_endpoint.get_all_memes(auth_token)
    get_meme_endpoint.check_that_status_is_200()
    get_meme_endpoint.check_response_is_not_empty()


@allure.feature("Memes")
@allure.story("Get meme")
@allure.title("Получение мема по его ID")
def test_get_single_meme(get_meme_endpoint, auth_token, new_meme_id):
    get_meme_endpoint.get_meme_by_id(new_meme_id, auth_token)
    get_meme_endpoint.check_that_status_is_200()
    get_meme_endpoint.check_meme_id_is(new_meme_id)


@allure.feature("Memes")
@allure.story("Update meme")
@allure.title("Обновление всех полей мема по его ID")
def test_update_meme(update_meme_endpoint, auth_token, new_meme_id):
    updated_body = {
        "id": new_meme_id,
        "text": "Обновленный текст мема",
        "url": "https://example.com",
        "tags": ["updated", "new"],
        "info": {"version": 2, "author": "qa_updated"},
    }
    update_meme_endpoint.update_meme(new_meme_id, updated_body, auth_token)
    update_meme_endpoint.check_that_status_is_200()
    update_meme_endpoint.check_meme_id_is(new_meme_id)
    update_meme_endpoint.check_meme_data_matches(updated_body)


@allure.feature("Memes")
@allure.story("Delete meme")
@allure.title("Удаление мема по его ID")
def test_delete_meme(delete_meme_endpoint, get_meme_endpoint, auth_token, new_meme_id):
    delete_meme_endpoint.delete_meme_by_id(new_meme_id, auth_token)
    delete_meme_endpoint.check_that_status_is_200()

    get_meme_endpoint.get_meme_by_id(new_meme_id, auth_token)
    get_meme_endpoint.check_that_status_is_404()


# --- НЕГАТИВНЫЕ ТЕСТЫ: ВАЛИДАЦИЯ И НЕСУЩЕСТВУЮЩИЙ ID ---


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
@allure.story("Get meme")
@allure.title("Получение несуществующего мема")
def test_get_non_existent_meme(get_meme_endpoint, auth_token):
    get_meme_endpoint.get_meme_by_id(NON_EXISTENT_ID, auth_token)
    get_meme_endpoint.check_that_status_is_404()


@allure.feature("Memes")
@allure.story("Update meme")
@allure.title("Обновление несуществующего мема")
def test_update_non_existent_meme(update_meme_endpoint, auth_token):
    body = {
        "id": NON_EXISTENT_ID,
        "text": "Текст",
        "url": "https://example.com",
        "tags": ["a"],
        "info": {},
    }
    update_meme_endpoint.update_meme(NON_EXISTENT_ID, body, auth_token)
    update_meme_endpoint.check_that_status_is_404()


@allure.feature("Memes")
@allure.story("Delete meme")
@allure.title("Удаление несуществующего мема")
def test_delete_non_existent_meme(delete_meme_endpoint, auth_token):
    delete_meme_endpoint.delete_meme_by_id(NON_EXISTENT_ID, auth_token)
    delete_meme_endpoint.check_that_status_is_404()


# --- НЕГАТИВНЫЕ ТЕСТЫ: БЕЗ АВТОРИЗАЦИИ ДЛЯ ВСЕХ ЭНДПОИНТОВ ---


@allure.feature("Memes")
@allure.story("Unauthorized access")
@allure.title("Создание мема без авторизации")
def test_create_meme_without_auth(create_meme_endpoint):
    body = {"text": "Мем", "url": "https://example.com", "tags": ["a"], "info": {}}
    create_meme_endpoint.create_new_meme(body, token=None)
    create_meme_endpoint.check_that_status_is_401()


@allure.feature("Memes")
@allure.story("Unauthorized access")
@allure.title("Получение всех мемов без авторизации")
def test_get_all_memes_without_auth(get_meme_endpoint):
    get_meme_endpoint.get_all_memes(token=None)
    get_meme_endpoint.check_that_status_is_401()


@allure.feature("Memes")
@allure.story("Unauthorized access")
@allure.title("Получение мема по ID без авторизации")
def test_get_single_meme_without_auth(get_meme_endpoint, new_meme_id):
    get_meme_endpoint.get_meme_by_id(new_meme_id, token=None)
    get_meme_endpoint.check_that_status_is_401()


@allure.feature("Memes")
@allure.story("Unauthorized access")
@allure.title("Обновление мема без авторизации")
def test_update_meme_without_auth(update_meme_endpoint, new_meme_id):
    body = {
        "id": new_meme_id,
        "text": "Текст",
        "url": "https://example.com",
        "tags": ["a"],
        "info": {},
    }
    update_meme_endpoint.update_meme(new_meme_id, body, token=None)
    update_meme_endpoint.check_that_status_is_401()


@allure.feature("Memes")
@allure.story("Unauthorized access")
@allure.title("Удаление мема без авторизации")
def test_delete_meme_without_auth(delete_meme_endpoint, new_meme_id):
    delete_meme_endpoint.delete_meme_by_id(new_meme_id, token=None)
    delete_meme_endpoint.check_that_status_is_401()

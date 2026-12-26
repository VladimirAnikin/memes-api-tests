import os
import pytest
from endpoints.authorize import Authorize
from endpoints.create_meme import CreateMeme
from endpoints.get_meme import GetMeme
from endpoints.update_meme import UpdateMeme
from endpoints.delete_meme import DeleteMeme

TOKEN_FILE = "token.txt"


@pytest.fixture()
def authorize_endpoint():
    return Authorize()


@pytest.fixture()
def create_meme_endpoint():
    return CreateMeme()


@pytest.fixture()
def get_meme_endpoint():
    return GetMeme()


@pytest.fixture()
def update_meme_endpoint():
    return UpdateMeme()


@pytest.fixture()
def delete_meme_endpoint():
    return DeleteMeme()


@pytest.fixture(scope="session")
def auth_token():
    auth_endpoint = Authorize()
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r", encoding="utf-8") as f:
            saved_token = f.read().strip()
        if saved_token and auth_endpoint.check_token_is_alive(saved_token):
            return saved_token

    auth_endpoint.get_token(payload={"name": "qa_automation_user"})
    auth_endpoint.check_that_status_is_200()
    new_token = auth_endpoint.json["token"]

    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(new_token)

    return new_token


@pytest.fixture()
def new_meme_id(create_meme_endpoint, delete_meme_endpoint, auth_token):
    body = {
        "text": "Тестовый мем из фикстуры",
        "url": "https://example.com",
        "tags": ["test", "python"],
        "info": {"author": "qa"},
    }
    create_meme_endpoint.create_new_meme(body, auth_token)
    meme_id = create_meme_endpoint.meme_id
    yield meme_id
    delete_meme_endpoint.delete_meme_by_id(meme_id, auth_token)

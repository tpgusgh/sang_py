from database.orm import User
from api.service import UserService
from database.repository import UserRepository


def test_user_sign_up(client, mocker):
    mocker.patch.object(UserService, "hash_password", return_value="hashed_password")
    mocker.patch.object(
        UserRepository,
        "create_user",
        return_value=User(id=1, username="test", password="hashed_password"),
    )
    body = {
        "username": "test",
        "password": "plain",
    }
    response = client.post("/users/sign-up", json=body)

    assert response.status_code == 201
    assert response.json() == {"id": 1, "username": "test"}
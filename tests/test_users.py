import pytest


@pytest.mark.parametrize(
    "username",
    ["John Smith", "_qww12!@#$%^&*(*)_+", "1fjsdHJK KHJ fdhaskj798"],
)
@pytest.mark.parametrize(
    "password",
    ["John Smith", "_qww12!@#$%^&*(*)_+", "1fjsdHJK KHJ fdhaskj798"],
)
@pytest.mark.parametrize(
    "email",
    [
        "John.Smith@gmail.COM",
        "123_asd@123.com",
        "hHgHhj@jHJKhjkHkj.tR",
    ],
)
@pytest.mark.parametrize(
    "is_active",
    [True, False],
)
def test_create_user(client, username, password, email, is_active):
    response = client.post(
        "/users",
        json={
            "username": username,
            "password": password,
            "email": email,
            "is_active": is_active,
        },
    )

    assert response.status_code == 201
    assert response.json()["username"] == username

    returned_email = response.json()["email"]
    u_name, domain = email.split("@")
    expected_email = f"{u_name}@{domain.lower()}"
    assert returned_email == expected_email

    assert response.json()["is_active"] == is_active
    assert int(response.json()["id"]) >= 0


def test_get_users(client):
    client.post(
        "/users",
        json={"username": "test", "password": "secret123", "email": "test@test.com"},
    )

    response = client.get("/users")
    assert response.status_code == 200


def test_not_found(client):
    response = client.get("/users/999")
    assert response.status_code == 404

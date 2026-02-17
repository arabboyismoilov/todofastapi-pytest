import pytest


@pytest.mark.asyncio
async def test_signup(client):
    data = {
        "username": "aziz",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)
    assert response.status_code == 200

    response_data = response.json()

    assert "id" in response_data
    assert response_data['username'] == 'aziz'


@pytest.mark.asyncio
async def test_signup_fail_case(client):
    data = {
        "username": "ali",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)
    assert response.status_code == 200

    response = await client.post("/signup", json=data)
    assert response.status_code == 409
    

@pytest.mark.asyncio
async def test_login(client):
    data = {
        "username": "ali2",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)
    assert response.status_code == 200

    response = await client.post("/login", json=data)

    assert response.status_code == 200

    response_data = response.json()
    assert 'access_token' in response_data


@pytest.mark.asyncio
async def test_login_fail_case(client):
    data = {
        "username": "ali3",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)
    assert response.status_code == 200

    data["username"] = 'ali4'
    response = await client.post("/login", json=data)

    assert response.status_code == 401

    data["username"] = 'ali3'
    data["password"] = '1235'
    response = await client.post("/login", json=data)

    assert response.status_code == 401
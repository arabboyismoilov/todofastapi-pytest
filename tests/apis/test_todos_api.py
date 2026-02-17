import pytest

@pytest.mark.asyncio
async def test_unauthenticated(client):
    response = await client.get("/todos")

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_get_all_todos(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = await client.get('/todos', headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_create_todo(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        'title': "Kitob oqish"
    }

    response = await client.post('/todos', json=data, headers=headers)
    assert response.status_code == 200

    response_data = response.json()

    assert response_data['title'] == 'Kitob oqish'
    assert response_data['completed'] == False
    assert "id" in response_data
    assert "created_at" in response_data


@pytest.mark.asyncio
async def test_get_todo(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        'title': "Kitob oqish"
    }

    response = await client.post('/todos', json=data, headers=headers)
    assert response.status_code == 200

    response_data = response.json()

    response = await client.get(f"/todos/{response_data['id']}", headers=headers)
    assert response.status_code == 200

    get_response_data = response.json()

    assert response_data['id'] == get_response_data['id']
    assert response_data['title'] == get_response_data['title']
    assert response_data['completed'] == get_response_data['completed']


@pytest.mark.asyncio
async def test_delete_todo(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        'title': "Kitob oqish"
    }

    response = await client.post('/todos', json=data, headers=headers)
    assert response.status_code == 200

    response_data = response.json()

    response = await client.delete(f"/todos/{response_data['id']}", headers=headers)
    assert response.status_code == 204

    response = await client.delete(f"/todos/{response_data['id']}", headers=headers)
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_todo_fail_permission(client, token):
    
    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        'title': "Kitob oqish"
    }

    response = await client.post('/todos', json=data, headers=headers)
    assert response.status_code == 200

    todo_id = response.json()["id"]


    data = {
        "username": "ali6",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)

    response = await client.post("/login", json=data)
    assert response.status_code == 200

    response_data = response.json()
    new_token = response_data['access_token']

    headers['Authorization'] = f"Bearer {new_token}"
    response = await client.delete(f"/todos/{todo_id}", headers=headers)
    assert response.status_code == 403



@pytest.mark.asyncio
async def test_update_todo(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        'title': "Kitob oqish"
    }

    response = await client.post('/todos', json=data, headers=headers)
    assert response.status_code == 200

    todo_id = response.json()["id"]

    paylaod = {
        "title": "Kitob oqish tugatdim", 
        "completed": True
    }
    response = await client.patch(f"/todos/{todo_id}", json=paylaod, headers=headers)
    assert response.status_code == 200

    response = await client.get(f"/todos/{todo_id}", headers=headers)
    response_data = response.json()
    assert response_data['title'] == "Kitob oqish tugatdim"
    assert response_data['completed']
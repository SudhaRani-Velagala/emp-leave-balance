from urllib import response

import pytest
from httpx import AsyncClient
import pytest_asyncio

@pytest.mark.asyncio
async def test_home(async_client):

    response = await async_client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Leave Management API"
    }

@pytest.mark.asyncio
async def test_create_post_success(async_client):

    response = await async_client.post("/employees", json={"name": "xxx", "email": "xxx@gmail.com", "department": "xxx"})
    print(response.status_code)
    print(response.json())
    data= response.json()
    assert response.status_code == 201
    assert data["name"] == "xxx"
    assert data["email"] == "xxx@gmail.com"
    assert data["department"] == 'xxx'
    assert "id" in data
    
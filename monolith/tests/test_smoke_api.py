import pytest
from httpx import AsyncClient

from monolith.app.presentation.api import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_create_and_list_products():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.post("/products", json={"name": "Desk", "price": 199.9})
        assert resp.status_code == 201
        body = resp.json()
        assert body["id"] == 1
        assert body["name"] == "Desk"

        resp2 = await ac.get("/products")
        assert resp2.status_code == 200
        products = resp2.json()
        assert len(products) == 1
        assert products[0]["name"] == "Desk"


import pytest
from starlette.testclient import TestClient

from src.product_api import app, products_db

pytestmark = pytest.mark.integration


@pytest.fixture(autouse=True)
def clean_db() -> None:
    products_db.clear()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def test_should_verify_full_product_lifecycle(client: TestClient) -> None:
    # 1. Unauthorized POST without API key -> 401
    resp = client.post("/products", json={"name": "Keyboard", "price": 199.99})
    assert resp.status_code == 401

    # 2. Authorized POST -> 201 Created with Location header
    resp = client.post(
        "/products",
        json={"name": "Keyboard", "price": 199.99},
        headers={"X-API-KEY": "secret-token"},
    )
    assert resp.status_code == 201
    assert "Location" in resp.headers
    assert resp.headers["Location"].startswith("/products/PROD-")
    product_id = resp.json()["id"]

    # 3. GET product by ID -> 200 OK
    resp = client.get(f"/products/{product_id}")
    assert resp.status_code == 200
    assert resp.json()["name"] == "Keyboard"
    assert resp.json()["price"] == 199.99

    # 4. DELETE product -> 204 No Content
    resp = client.delete(f"/products/{product_id}")
    assert resp.status_code == 204

    # 5. Subsequent GET -> 404 Not Found
    resp = client.get(f"/products/{product_id}")
    assert resp.status_code == 404

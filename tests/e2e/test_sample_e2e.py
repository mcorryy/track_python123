import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
ITEMS: dict[str, float] = {}


@app.post("/items/{name}")
def create_item(name: str, price: float):
    ITEMS[name] = price
    return {"name": name, "price": price}


@app.get("/items/{name}")
def get_item(name: str):
    if name not in ITEMS:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"name": name, "price": ITEMS[name]}


client = TestClient(app)


@pytest.mark.e2e
def test_e2e_full_item_lifecycle() -> None:
    # 1. Create item
    res_post = client.post("/items/widget?price=19.99")
    assert res_post.status_code == 200

    # 2. Query item
    res_get = client.get("/items/widget")
    assert res_get.status_code == 200
    assert res_get.json() == {"name": "widget", "price": 19.99}

    # 3. Query non-existent item
    res_missing = client.get("/items/nonexistent")
    assert res_missing.status_code == 404

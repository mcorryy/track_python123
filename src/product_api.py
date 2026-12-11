from typing import Any

from fastapi import FastAPI, Header, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI(title="Product API")

products_db: dict[str, dict[str, Any]] = {}


class ProductCreate(BaseModel):
    name: str
    price: float


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(
    product: ProductCreate,
    response: Response,
    x_api_key: str = Header(None),
) -> dict[str, Any]:
    if x_api_key != "secret-token":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API Key")

    product_id = f"PROD-{len(products_db) + 1}"
    record = {"id": product_id, "name": product.name, "price": product.price}
    products_db[product_id] = record

    response.headers["Location"] = f"/products/{product_id}"
    return record


@app.get("/products/{product_id}")
def get_product(product_id: str) -> dict[str, Any]:
    if product_id not in products_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return products_db[product_id]


@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str) -> Response:
    if product_id not in products_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    del products_db[product_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)

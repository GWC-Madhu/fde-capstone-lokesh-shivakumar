import os
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Product Management API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "X-API-Key"],
)


class Product(BaseModel):
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    price: float = Field(gt=0, allow_inf_nan=False)
    quantity: int = Field(ge=0)


products: dict[int, Product] = {}
next_id = 1


def check_api_key(x_api_key: Annotated[str | None, Header()] = None):
    expected = os.getenv("PRODUCT_API_KEY")
    if not expected:
        raise HTTPException(503, "API key not configured")
    if not x_api_key or not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise HTTPException(401, "Invalid or missing API key")


@app.post("/products", status_code=201, dependencies=[Depends(check_api_key)])
def create_product(product: Product):
    global next_id
    product_id = next_id
    next_id += 1
    products[product_id] = product
    return {"id": product_id, **product.model_dump()}


@app.get("/products", dependencies=[Depends(check_api_key)])
def list_products(category: str | None = None):
    return [
        {"id": product_id, **product.model_dump()}
        for product_id, product in products.items()
        if category is None or product.category == category
    ]


@app.get("/products/{product_id}", dependencies=[Depends(check_api_key)])
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(404, "Product not found")
    return {"id": product_id, **products[product_id].model_dump()}


@app.put("/products/{product_id}", dependencies=[Depends(check_api_key)])
def update_product(product_id: int, product: Product):
    if product_id not in products:
        raise HTTPException(404, "Product not found")
    products[product_id] = product
    return {"id": product_id, **product.model_dump()}


@app.delete("/products/{product_id}", status_code=204, dependencies=[Depends(check_api_key)])
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(404, "Product not found")
    del products[product_id]

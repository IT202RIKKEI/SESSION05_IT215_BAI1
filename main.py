from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
app = FastAPI()
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]


class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.post("/products")
def create_product(product: ProductCreate, status=status.HTTP_201_CREATED):
    # check id đã tồn tại
    exists_id = next(
        (p for p in products if p.get("code") == product.code), None)

    if exists_id is not None:
        raise HTTPException(
            status_code=409,
            detail="Lỗi: mã sản phẩm đã tồn tại"
        )

    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }

    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }

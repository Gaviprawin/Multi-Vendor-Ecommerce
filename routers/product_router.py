from fastapi import APIRouter
from fastapi import Depends
import logging

from jose import jwt

from database import SessionLocal

from models.user_model import User
from models.product_model import Product

from schemas.product_schema import ProductSchema

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

from fastapi.security import OAuth2PasswordBearer

router = APIRouter(
    tags=["Product Management"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/products")
def add_product(

    data: ProductSchema,

    token: str = Depends(
        oauth2_scheme
    )
):

    payload = jwt.decode(

        token,

        SECRET_KEY,

        algorithms=[
            ALGORITHM
        ]
    )

    email = payload.get("sub")

    db = SessionLocal()

    user = db.query(
        User
    ).filter(
        User.email == email
    ).first()

    product = Product(

        product_name=
        data.product_name,

        description=
        data.description,

        category=
        data.category,

        price=
        data.price,

        quantity=
        data.quantity,

        vendor_id=
        user.id
    )

    db.add(product)

    db.commit()

    logging.info(
        f"Product Created: {product.product_name}"
    )

    return {
        "message":
        "Product Added"
    }


@router.get("/products/search")
def search_product(
    keyword: str
):

    db = SessionLocal()

    return db.query(
        Product
    ).filter(
        Product.product_name.contains(
            keyword
        )
    ).all()


@router.get("/products/category")
def category_filter(
    category: str
):

    db = SessionLocal()

    return db.query(
        Product
    ).filter(
        Product.category == category
    ).all()



@router.get("/products/price")
def price_filter(
    min_price: float,
    max_price: float
):

    db = SessionLocal()

    return db.query(
        Product
    ).filter(
        Product.price >= min_price,
        Product.price <= max_price
    ).all()


@router.get("/products/all")
def all_products(
    page: int = 1,
    limit: int = 5
):

    db = SessionLocal()

    offset = (
        page - 1
    ) * limit

    return db.query(
        Product
    ).offset(
        offset
    ).limit(
        limit
    ).all()

@router.get("/products")
def get_products():

    db = SessionLocal()

    return db.query(
        Product
    ).all()

@router.get("/products/{id}")
def get_product(
    id: int
):

    db = SessionLocal()

    return db.query(
        Product
    ).filter(
        Product.id == id
    ).first()

@router.put("/products/{id}")
def update_product(

    id: int,

    data: ProductSchema
):

    db = SessionLocal()

    product = db.query(
        Product
    ).filter(
        Product.id == id
    ).first()

    product.product_name = data.product_name

    product.description = data.description

    product.category = data.category

    product.price = data.price

    product.quantity = data.quantity

    db.commit()

    logging.info(
        f"Product Updated: {product.product_name}"
    )

    return {
        "message":
        "Product Updated"
    }

@router.delete("/products/{id}")
def delete_product(
    id: int
):

    db = SessionLocal()

    product = db.query(
        Product
    ).filter(
        Product.id == id
    ).first()

    db.delete(product)

    logging.info(
        f"Product Deleted: {product.product_name}"
    )

    db.commit()

    return {
        "message":
        "Product Deleted"
    }


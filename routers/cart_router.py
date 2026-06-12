from fastapi import APIRouter
from fastapi import Depends

from jose import jwt

from database import SessionLocal

from models.user_model import User
from models.cart_model import Cart
from models.cart_item_model import CartItem

from schemas.cart_schema import CartItemSchema

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

from fastapi.security import OAuth2PasswordBearer

router = APIRouter(
    tags=["Cart Management"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/cart/add")
def add_to_cart(

    data: CartItemSchema,

    token: str = Depends(
        oauth2_scheme
    )
):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    email = payload.get("sub")

    db = SessionLocal()

    user = db.query(User).filter(
        User.email == email
    ).first()

    cart = db.query(Cart).filter(
        Cart.customer_id == user.id
    ).first()

    if not cart:

        cart = Cart(
            customer_id=user.id
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)

    item = CartItem(

        cart_id=cart.id,

        product_id=data.product_id,

        quantity=data.quantity
    )

    db.add(item)

    db.commit()

    return {
        "message":
        "Added To Cart"
    }

@router.get("/cart")
def view_cart(

    token: str = Depends(
        oauth2_scheme
    )
):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    email = payload.get("sub")

    db = SessionLocal()

    user = db.query(User).filter(
        User.email == email
    ).first()

    cart = db.query(Cart).filter(
        Cart.customer_id == user.id
    ).first()

    if not cart:

        return []

    return db.query(
        CartItem
    ).filter(
        CartItem.cart_id == cart.id
    ).all()

@router.put("/cart/{item_id}")
def update_quantity(

    item_id: int,

    data: CartItemSchema
):

    db = SessionLocal()

    item = db.query(
        CartItem
    ).filter(
        CartItem.id == item_id
    ).first()

    item.quantity = data.quantity

    db.commit()

    return {
        "message":
        "Quantity Updated"
    }

@router.delete("/cart/{item_id}")
def remove_cart_item(
    item_id: int
):

    db = SessionLocal()

    item = db.query(
        CartItem
    ).filter(
        CartItem.id == item_id
    ).first()

    db.delete(item)

    db.commit()

    return {
        "message":
        "Removed From Cart"
    }
from fastapi import APIRouter
from fastapi import Depends
import logging
from jose import jwt

from database import SessionLocal

from models.user_model import User
from models.product_model import Product
from models.cart_model import Cart
from models.cart_item_model import CartItem
from models.order_model import Order
from models.order_item_model import OrderItem

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

from fastapi.security import OAuth2PasswordBearer

router = APIRouter(
    tags=["Order Management"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/orders/place")
def place_order(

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

    user = db.query(User).filter(
        User.email == email
    ).first()

    cart = db.query(Cart).filter(
        Cart.customer_id == user.id
    ).first()

    if not cart:

        return {
            "message":
            "Cart Empty"
        }

    cart_items = db.query(
        CartItem
    ).filter(
        CartItem.cart_id == cart.id
    ).all()

    total = 0

    for item in cart_items:

        product = db.query(
            Product
        ).filter(
            Product.id == item.product_id
        ).first()

        total += (
            product.price *
            item.quantity
        )

    order = Order(

        customer_id=user.id,

        total_amount=total
    )

    db.add(order)

    db.commit()

    logging.info(
        f"Order Created: {order.id}"
    )

    db.refresh(order)

    for item in cart_items:

        product = db.query(
            Product
        ).filter(
            Product.id == item.product_id
        ).first()

        order_item = OrderItem(

            order_id=order.id,

            product_id=product.id,

            quantity=item.quantity,

            price=product.price
        )

        db.add(order_item)

    db.commit()

    return {

        "message":
        "Order Placed",

        "order_id":
        order.id
    }

@router.get("/orders")
def order_history(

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

    user = db.query(User).filter(
        User.email == email
    ).first()

    return db.query(
        Order
    ).filter(
        Order.customer_id == user.id
    ).all()

@router.get("/orders/{order_id}")
def order_details(
    order_id: int
):

    db = SessionLocal()

    return db.query(
        OrderItem
    ).filter(
        OrderItem.order_id ==
        order_id
    ).all()

@router.put("/orders/cancel/{order_id}")
def cancel_order(
    order_id: int
):

    db = SessionLocal()

    order = db.query(
        Order
    ).filter(
        Order.id == order_id
    ).first()

    if not order:

        return {
            "message":
            "Order Not Found"
        }

    order.status = "CANCELLED"

    db.commit()

    logging.info(
        f"Order Cancelled: {order.id}"
    )

    return {
        "message":
        "Order Cancelled"
    }

@router.put("/orders/status/{order_id}")
def update_order_status(

    order_id: int,

    status: str
):

    db = SessionLocal()

    order = db.query(
        Order
    ).filter(
        Order.id == order_id
    ).first()

    order.status = status

    db.commit()

    return {

        "message":
        "Status Updated"
    }
from fastapi import APIRouter
from fastapi import Depends

from jose import jwt

from database import SessionLocal

from models.user_model import User
from models.wishlist_model import Wishlist

from schemas.wishlist_schema import WishlistSchema

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

from fastapi.security import OAuth2PasswordBearer

router = APIRouter(
    tags=["Wishlist"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/wishlist/add")
def add_wishlist(

    data: WishlistSchema,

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

    wishlist = Wishlist(

        customer_id=user.id,

        product_id=data.product_id
    )

    db.add(wishlist)

    db.commit()

    return {
        "message":
        "Added To Wishlist"
    }

@router.get("/wishlist")
def view_wishlist(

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

    return db.query(
        Wishlist
    ).filter(
        Wishlist.customer_id == user.id
    ).all()

@router.delete("/wishlist/{id}")
def remove_wishlist(
    id: int
):

    db = SessionLocal()

    item = db.query(
        Wishlist
    ).filter(
        Wishlist.id == id
    ).first()

    if not item:

        return {
            "message":
            "Wishlist Item Not Found"
        }

    db.delete(item)

    db.commit()

    return {
        "message":
        "Removed From Wishlist"
    }
from fastapi import APIRouter
from fastapi import Depends
import logging

from fastapi.security import OAuth2PasswordBearer
from fastapi.security import OAuth2PasswordRequestForm

from jose import jwt
from jose import JWTError

from database import SessionLocal

from models.user_model import User

from schemas.user_schema import (
    UserRegister,
    ChangePassword,
    ForgotPassword,
    ResetPassword
)

from utils.jwt_handler import (
    hash_password,
    verify_password,
    create_access_token,
    SECRET_KEY,
    ALGORITHM
)

router = APIRouter(
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


@router.post("/register")
def register(
    user: UserRegister
):

    db = SessionLocal()

    existing = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing:

        return {
            "message":
            "Email Already Exists"
        }

    new_user = User(

        name=user.name,

        email=user.email,

        password=hash_password(
            user.password
        ),

        role=user.role
    )

    db.add(new_user)

    db.commit()

    return {
        "message":
        "User Registered Successfully"
    }


@router.post("/login")
def login(
    form_data:
    OAuth2PasswordRequestForm = Depends()
):

    db = SessionLocal()

    user = db.query(User).filter(
        User.email ==
        form_data.username
    ).first()

    if not user:

        return {
            "message":
            "User Not Found"
        }

    if not verify_password(

        form_data.password,

        user.password
    ):

        return {
            "message":
            "Invalid Password"
        }

    token = create_access_token(

        {
            "sub": user.email,

            "role": user.role
        }
    )

    logging.info(
        f"User Login: {user.email}"
    )

    return {

        "access_token":
        token,

        "token_type":
        "bearer"
    }


@router.get("/profile")
def get_profile(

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

    return {

        "email":
        payload.get("sub"),

        "role":
        payload.get("role")
    }


@router.put("/change-password")
def change_password(

    data: ChangePassword,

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

    email = payload.get(
        "sub"
    )

    db = SessionLocal()

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not verify_password(

        data.old_password,

        user.password
    ):

        return {
            "message":
            "Wrong Password"
        }

    user.password = hash_password(
        data.new_password
    )

    db.commit()

    return {
        "message":
        "Password Updated"
    }


@router.post("/forgot-password")
def forgot_password(

    data: ForgotPassword
):

    db = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        return {
            "message":
            "Email Not Found"
        }

    return {
        "message":
        "Email Verified"
    }


@router.post("/reset-password")
def reset_password(

    data: ResetPassword
):

    db = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        return {
            "message":
            "User Not Found"
        }

    user.password = hash_password(
        data.new_password
    )

    db.commit()

    return {
        "message":
        "Password Reset Successful"
    }


@router.post("/refresh-token")
def refresh_token(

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

    new_token = create_access_token(

        {
            "sub":
            payload.get("sub"),

            "role":
            payload.get("role")
        }
    )

    return {

        "access_token":
        new_token
    }
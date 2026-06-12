from fastapi import Depends
from fastapi import HTTPException

from jose import jwt

from fastapi.security import OAuth2PasswordBearer

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


def admin_only(
    token: str = Depends(oauth2_scheme)
):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    if payload.get("role") != "SUPER_ADMIN":

        raise HTTPException(
            status_code=403,
            detail="Admin Only"
        )

    return payload


def vendor_only(
    token: str = Depends(oauth2_scheme)
):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    if payload.get("role") != "VENDOR":

        raise HTTPException(
            status_code=403,
            detail="Vendor Only"
        )

    return payload


def customer_only(
    token: str = Depends(oauth2_scheme)
):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    if payload.get("role") != "CUSTOMER":

        raise HTTPException(
            status_code=403,
            detail="Customer Only"
        )

    return payload
from fastapi import APIRouter
from fastapi import Depends

from jose import jwt

from database import SessionLocal

from models.user_model import User
from models.vendor_model import Vendor

from schemas.vendor_schema import (
    VendorCreate,
    VendorUpdate
)

from utils.jwt_handler import (
    SECRET_KEY,
    ALGORITHM
)

from fastapi.security import OAuth2PasswordBearer

router = APIRouter(
    tags=["Vendor Management"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/vendor/profile")
def create_vendor_profile(

    data: VendorCreate,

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

    vendor = Vendor(

        user_id=user.id,

        business_name=
        data.business_name,

        gst_number=
        data.gst_number,

        contact_number=
        data.contact_number,

        address=
        data.address
    )

    db.add(vendor)

    db.commit()

    return {
        "message":
        "Vendor Profile Created"
    }
@router.get("/vendor/profile")
def view_vendor_profile(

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

    vendor = db.query(Vendor).filter(
        Vendor.user_id == user.id
    ).first()

    return vendor

@router.put("/vendor/profile")
def update_vendor_profile(

    data: VendorUpdate,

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

    vendor = db.query(Vendor).filter(
        Vendor.user_id == user.id
    ).first()

    vendor.business_name = data.business_name

    vendor.gst_number = data.gst_number

    vendor.contact_number = data.contact_number

    vendor.address = data.address

    vendor.status = data.status

    db.commit()

    return {
        "message":
        "Vendor Updated"
    }

@router.get("/vendor/dashboard")
def vendor_dashboard(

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

        "vendor_email":
        payload.get("sub"),

        "status":
        "Vendor Dashboard Ready"
    }
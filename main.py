from fastapi import FastAPI
import logging

from database import Base
from database import engine

from fastapi import Request
from fastapi.responses import JSONResponse

from models.user_model import User
from models.vendor_model import Vendor
from models.category_model import Category
from models.product_model import Product
from models.cart_model import Cart
from models.cart_item_model import CartItem
from models.order_model import Order
from models.order_item_model import OrderItem
from models.payment_model import Payment
from models.inventory_log_model import InventoryLog
from models.wishlist_model import Wishlist
from models.review_model import Review
from models.audit_log_model import AuditLog


from routers import auth_router
from routers import vendor_router
from routers import category_router
from routers import product_router
from routers import cart_router
from routers import order_router
from routers import payment_router
from routers import inventory_router
from routers import review_router
from routers import wishlist_router
from routers import report_router

Base.metadata.create_all(
    bind=engine
)

app = FastAPI()

@app.exception_handler(Exception)
async def global_exception_handler(

    request: Request,

    exc: Exception
):

    return JSONResponse(

        status_code=500,

        content={

            "message":
            str(exc)
        }
    )

app.include_router(auth_router.router)
app.include_router(vendor_router.router)
app.include_router(category_router.router)
app.include_router(product_router.router)
app.include_router(cart_router.router)
app.include_router(order_router.router)
app.include_router(payment_router.router)
app.include_router(inventory_router.router)
app.include_router(review_router.router)
app.include_router(wishlist_router.router)
app.include_router(report_router.router)


@app.get("/")
def home():

    return {
        "project":
        "Multi Vendor Ecommerce"
    }

logging.basicConfig(
    filename="logs/app.log",
    filemode="a",
    level=logging.INFO,
    force=True,
    format="%(asctime)s - %(message)s"
)
# logging.warning("APPLICATION STARTED")
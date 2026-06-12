from fastapi import APIRouter

from database import SessionLocal

from models.product_model import Product
from models.inventory_log_model import InventoryLog

router = APIRouter(
    tags=["Inventory Management"]
)

@router.put("/inventory/stock-in/{product_id}")
def stock_in(

    product_id: int,

    quantity: int
):

    db = SessionLocal()

    product = db.query(
        Product
    ).filter(
        Product.id == product_id
    ).first()

    product.quantity += quantity

    log = InventoryLog(

        product_id=product.id,

        action="STOCK_IN",

        quantity=quantity
    )

    db.add(log)

    db.commit()

    return {
        "message":
        "Stock Added"
    }

@router.put("/inventory/stock-out/{product_id}")
def stock_out(

    product_id: int,

    quantity: int
):

    db = SessionLocal()

    product = db.query(
        Product
    ).filter(
        Product.id == product_id
    ).first()

    if product.quantity < quantity:

        return {
            "message":
            "Insufficient Stock"
        }

    product.quantity -= quantity

    log = InventoryLog(

        product_id=product.id,

        action="STOCK_OUT",

        quantity=quantity
    )

    db.add(log)

    db.commit()

    return {
        "message":
        "Stock Reduced"
    }

@router.get("/inventory/low-stock")
def low_stock_products():

    db = SessionLocal()

    products = db.query(
        Product
    ).filter(
        Product.quantity < 5
    ).all()

    return products
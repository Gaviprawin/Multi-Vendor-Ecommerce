from fastapi import APIRouter

from database import SessionLocal

from utils.role_checker import admin_only
from fastapi import APIRouter, Depends

from models.user_model import User
from models.vendor_model import Vendor
from models.product_model import Product
from models.order_model import Order
from models.payment_model import Payment

router = APIRouter(
    tags=["Reports & Analytics"]
)

@router.get("/admin/dashboard")
def admin_dashboard(

    payload = Depends(
        admin_only
    )
):

    db = SessionLocal()

    return {

        "total_users":
        db.query(User).count(),

        "total_vendors":
        db.query(Vendor).count(),

        "total_products":
        db.query(Product).count(),

        "total_orders":
        db.query(Order).count()
    }
@router.get("/admin/revenue")
def revenue_report():

    db = SessionLocal()

    payments = db.query(
        Payment
    ).all()

    revenue = 0

    for payment in payments:

        if payment.status == "SUCCESS":

            revenue += payment.amount

    return {

        "total_revenue":
        revenue
    }
@router.get("/vendor/dashboard/{vendor_id}")
def vendor_dashboard(
    vendor_id: int
):

    db = SessionLocal()

    total_products = db.query(
        Product
    ).filter(
        Product.vendor_id == vendor_id
    ).count()

    total_orders = db.query(
        Order
    ).count()

    return {

        "vendor_id":
        vendor_id,

        "total_products":
        total_products,

        "total_orders":
        total_orders
    }

@router.get("/vendor/revenue/{vendor_id}")
def vendor_revenue(
    vendor_id: int
):

    db = SessionLocal()

    products = db.query(
        Product
    ).filter(
        Product.vendor_id == vendor_id
    ).all()

    revenue = 0

    for product in products:

        revenue += (
            product.price *
            product.quantity
        )

    return {

        "vendor_id":
        vendor_id,

        "revenue":
        revenue
    }
@router.get("/reports/top-products")
def top_products():

    db = SessionLocal()

    products = db.query(
        Product
    ).order_by(
        Product.quantity.desc()
    ).limit(5).all()

    return products
@router.get("/reports/low-stock")
def low_stock():

    db = SessionLocal()

    products = db.query(
        Product
    ).filter(
        Product.quantity < 5
    ).all()

    return products
@router.get("/reports/payment-summary")
def payment_summary():

    db = SessionLocal()

    success = db.query(
        Payment
    ).filter(
        Payment.status == "SUCCESS"
    ).count()

    failed = db.query(
        Payment
    ).filter(
        Payment.status == "FAILED"
    ).count()

    pending = db.query(
        Payment
    ).filter(
        Payment.status == "PENDING"
    ).count()

    return {

        "success":
        success,

        "failed":
        failed,

        "pending":
        pending
    }
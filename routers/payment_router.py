from fastapi import APIRouter

from database import SessionLocal

from models.payment_model import Payment
from models.order_model import Order

router = APIRouter(
    tags=["Payment Module"]
)

@router.post("/payments/{order_id}")
def create_payment(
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

    payment = Payment(

        order_id=order.id,

        amount=order.total_amount,

        status="SUCCESS"
    )

    db.add(payment)

    db.commit()

    return {

        "message":
        "Payment Successful"
    }

@router.get("/payments")
def payment_history():

    db = SessionLocal()

    return db.query(
        Payment
    ).all()

@router.get("/payments/status/{payment_id}")
def payment_status(
    payment_id: int
):

    db = SessionLocal()

    payment = db.query(
        Payment
    ).filter(
        Payment.id == payment_id
    ).first()

    if not payment:

        return {
            "message":
            "Payment Not Found"
        }

    return {

        "payment_id":
        payment.id,

        "order_id":
        payment.order_id,

        "amount":
        payment.amount,

        "status":
        payment.status
    }
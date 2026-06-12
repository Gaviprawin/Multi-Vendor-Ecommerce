from fastapi import APIRouter

from database import SessionLocal

from models.review_model import Review

from schemas.review_schema import ReviewSchema

router = APIRouter(
    tags=["Reviews & Ratings"]
)


@router.post("/reviews")
def add_review(
    data: ReviewSchema
):

    db = SessionLocal()

    review = Review(

        product_id=data.product_id,

        customer_id=1,

        rating=data.rating,

        comment=data.comment
    )

    db.add(review)

    db.commit()

    return {
        "message": "Review Added"
    }


@router.get("/reviews/{product_id}")
def get_reviews(
    product_id: int
):

    db = SessionLocal()

    return db.query(
        Review
    ).filter(
        Review.product_id == product_id
    ).all()


@router.put("/reviews/{review_id}")
def update_review(
    review_id: int,
    data: ReviewSchema
):

    db = SessionLocal()

    review = db.query(
        Review
    ).filter(
        Review.id == review_id
    ).first()

    review.rating = data.rating

    review.comment = data.comment

    db.commit()

    return {
        "message": "Review Updated"
    }


@router.delete("/reviews/{review_id}")
def delete_review(
    review_id: int
):

    db = SessionLocal()

    review = db.query(
        Review
    ).filter(
        Review.id == review_id
    ).first()

    db.delete(review)

    db.commit()

    return {
        "message": "Review Deleted"
    }
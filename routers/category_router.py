from fastapi import APIRouter

from database import SessionLocal

from models.category_model import Category

from schemas.category_schema import CategorySchema

router = APIRouter(
    tags=["Category Management"]
)


@router.post("/categories")
def create_category(
    data: CategorySchema
):

    db = SessionLocal()

    category = Category(
        name=data.name
    )

    db.add(category)

    db.commit()

    return {
        "message":
        "Category Created"
    }


@router.get("/categories")
def get_categories():

    db = SessionLocal()

    return db.query(
        Category
    ).all()


@router.put("/categories/{id}")
def update_category(
    id: int,
    data: CategorySchema
):

    db = SessionLocal()

    category = db.query(
        Category
    ).filter(
        Category.id == id
    ).first()

    category.name = data.name

    db.commit()

    return {
        "message":
        "Category Updated"
    }


@router.delete("/categories/{id}")
def delete_category(
    id: int
):

    db = SessionLocal()

    category = db.query(
        Category
    ).filter(
        Category.id == id
    ).first()

    db.delete(category)

    db.commit()

    return {
        "message":
        "Category Deleted"
    }
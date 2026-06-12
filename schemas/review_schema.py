from pydantic import BaseModel


class ReviewSchema(BaseModel):

    product_id: int

    rating: float

    comment: str
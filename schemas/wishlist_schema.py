from pydantic import BaseModel


class WishlistSchema(BaseModel):

    product_id: int
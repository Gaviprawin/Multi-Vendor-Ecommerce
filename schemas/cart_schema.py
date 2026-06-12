from pydantic import BaseModel


class CartItemSchema(BaseModel):

    product_id: int

    quantity: int
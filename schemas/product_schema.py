from pydantic import BaseModel


class ProductSchema(BaseModel):

    product_name: str

    description: str

    category: str

    price: float

    quantity: int
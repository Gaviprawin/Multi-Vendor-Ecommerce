from pydantic import BaseModel


class VendorCreate(BaseModel):

    business_name: str

    gst_number: str

    contact_number: str

    address: str


class VendorUpdate(BaseModel):

    business_name: str

    gst_number: str

    contact_number: str

    address: str

    status: str
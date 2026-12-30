from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from uuid import UUID


class Dimensions(BaseModel):
    width: float
    height: float
    depth: float

class Reviews(BaseModel):
    rating: float
    comment: str
    date: datetime
    reviewer_name: str | None = Field(default=None, alias="reviewerName")
    reviewer_email: EmailStr| None = Field(default=None,alias="reviewerEmail")

class MetaData(BaseModel):
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime= Field(alias="updatedAt")
    bar_code: str = Field(alias="barcode")
    qr_code: str = Field(alias="qrCode")

class Product(BaseModel):
    id: int
    title: str
    description: str | None = None
    category: str
    price: float
    discount_percentage: float = Field(alias="discountPercentage")
    rating: float
    stock: int
    tags: list[str]
    brand: str | None = None
    sku: str
    weight: float
    dimensions: Dimensions
    warranty_information: str = Field(alias="warrantyInformation")
    shipping_information: str = Field(alias="shippingInformation")
    availability_status: str = Field(alias="availabilityStatus")
    reviews: list[Reviews] | None = None
    return_policy: str | None = Field(default=None, alias="returnPolicy")
    minimum_order_quantity: int | None = Field(default=None, alias="minimumOrderQuantity")
    meta: MetaData
    images: list[str]
    thumbnail: str

class ProductResponse(BaseModel):
    products: list[Product]
    total: int
    skip: int 
    limit: int

class BatchMetadaSchema(BaseModel):
    success: bool
    size: int = Field(ge=0)
    start: int = Field(ge=0)
    count: int = Field(ge=0)
    error: str | None = None

class SyncResponse(BaseModel):
    requested_count: int
    synced_count: int
    successful_batches: int
    failed_batches: int
    errors: list[str]

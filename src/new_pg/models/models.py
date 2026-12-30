from uuid import UUID, uuid4
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, CheckConstraint, ForeignKey
from sqlalchemy.types import Numeric
from decimal import Decimal
from datetime import datetime, timezone

class Base(DeclarativeBase):
    pass

class Products(Base):
    __tablename__ = "products"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )
    platform_id: Mapped[int] = mapped_column(unique=True) # already indexed when unique=True
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    category: Mapped[str] = mapped_column(String(255))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    discount_percentage: Mapped[Decimal] = mapped_column(Numeric(10,2))
    rating: Mapped[Decimal] = mapped_column(Numeric(10,2))
    stock: Mapped[int]
    
    brand: Mapped[str | None]
    sku: Mapped[str]
    weight: Mapped[Decimal] = mapped_column(Numeric(10,2))
    width: Mapped[Decimal] = mapped_column(Numeric(10,2))
    height: Mapped[Decimal] = mapped_column(Numeric(10,2))
    depth: Mapped[Decimal] = mapped_column(Numeric(10,2))
    warranty_information: Mapped[str]
    shipping_information: Mapped[str]
    availability_status: Mapped[str]
    return_policy: Mapped[str | None] = mapped_column(nullable=True)
    minimum_order_quantity: Mapped[int | None] = mapped_column(nullable=True)
    thumbnail: Mapped[str]

    #relationships
    tags: Mapped[list["ProductTags"]] = relationship(back_populates="product", cascade="all, delete-orphan")
    reviews: Mapped[list["Reviews"]] = relationship(back_populates="product", cascade="all, delete-orphan")
    meta: Mapped["MetaData"] = relationship(back_populates="product", cascade="all, delete-orphan")
    images: Mapped[list["Images"]] = relationship(back_populates="product", cascade="all, delete-orphan")


    #contraints
    __table_args__ = (
        CheckConstraint("stock >= 0", name="ck_products_stock_nonnegative"),
    )

class Images(Base):
    __tablename__ = "images"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    product_id: Mapped[UUID] =  mapped_column(
        ForeignKey("products.platform_id",  ondelete="CASCADE")
    )
    url: Mapped[str]

    product: Mapped["Products"]  = relationship(back_populates="images")

class MetaData(Base):
    __tablename__ = "metadata"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    product_id: Mapped[UUID] = mapped_column(
        ForeignKey("products.platform_id", ondelete="CASCADE"),
        unique=True
    )
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(tz=timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(tz=timezone.utc))
    bar_code: Mapped[str] = mapped_column()
    qr_code: Mapped[str] = mapped_column()

    # relationships
    product: Mapped["Products"] = relationship(back_populates="meta")


class ProductTags(Base):
    __tablename__= "product_tags"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )
    product_id: Mapped[UUID] = mapped_column(
        ForeignKey("products.platform_id", ondelete="CASCADE")
    )
    tag_name: Mapped[str]

    product: Mapped["Products"] = relationship(back_populates="tags")


class Reviews(Base):
    __tablename__ = "reviews"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )
    product_id: Mapped[UUID] = mapped_column(
        ForeignKey("products.platform_id", ondelete="CASCADE")
    )
    rating: Mapped[Decimal] = mapped_column(Numeric(10,2 ))
    comment: Mapped[str]
    date: Mapped[datetime]
    reviewer_name: Mapped[str | None] = mapped_column(String(255))
    reviewer_email: Mapped[str | None] = mapped_column(String(255))

    product: Mapped["Products"] = relationship(back_populates="reviews")

class BatchMetadata(Base):
    __tablename__ = "batch_metadata"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )
    success: Mapped[bool]
    size: Mapped[int]
    start: Mapped[int]
    count: Mapped[int]
    error: Mapped[str] = mapped_column(nullable=True)

    __table_args__= (
        CheckConstraint("start >= 0", name="ck_products_start_nonnegative"),
        CheckConstraint("count >= 0", name="ck_batch_count_nonnegative"),
        CheckConstraint("size >= 0", name="ck_batch_size_nonnegative"), 
    )
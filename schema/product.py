from pydantic import BaseModel, ConfigDict
from uuid import UUID
from decimal import Decimal
from typing import Optional
from datetime import datetime


class CategoryResponse(BaseModel):
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)


class CreateProduct(BaseModel):
    name: str
    category_id: UUID
    price: Decimal
    quantity: int = 0
    min_stock_level: int = 3


class Product(BaseModel):
    id: UUID
    name: str
    sku: str
    price: Decimal
    quantity: int
    min_stock_level: int
    is_active: bool
    category: CategoryResponse
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UpdateProduct(BaseModel):
    name: Optional[str] = None
    price: Optional[Decimal] = None
    quantity: Optional[int] = None
    category_id: Optional[UUID] = None

class productSummary(BaseModel):
    total_products: int
    total_quantity: int
    low_stock: int
    out_of_stock: int

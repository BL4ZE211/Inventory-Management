from pydantic import BaseModel, ConfigDict
from uuid import UUID
from models.StockMovements import MovementType
from .users import Userdata
from datetime import datetime


class CreateStockMovement(BaseModel):
    product_id: UUID
    movement_type: MovementType
    quantity: int
    reason: str | None = None

class StockMovement(BaseModel):
    id: UUID
    product_id: UUID
    movement_type: MovementType
    quantity: int
    previous_quantity: int
    new_quantity: int
    reason: str | None = None
    created_at: datetime
    user: Userdata

    model_config = ConfigDict(from_attributes=True)

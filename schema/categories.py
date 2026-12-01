from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime


class CreateCategory(BaseModel):
    name: str
    category_description: str

class Category(BaseModel):
    id: UUID
    name: str
    category_description: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

from sqlalchemy.orm import Session
from models.categories import Categories
from uuid import UUID
from fastapi import HTTPException, status


class CategoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 10):
        return self.db.query(Categories).offset(skip).limit(limit).all()

    def get_category_by_name(self, name: str):
        return self.db.query(Categories).filter(Categories.name == name).first()

    def create_category(self, category: Categories):
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def get_category_by_id(self, id: UUID):
        return self.db.query(Categories).filter(Categories.id == id).first()

    def get_category_name_by_id(self, id: UUID):
        category = self.db.query(Categories).filter(Categories.id == id).first()

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No category found with the id {id}"
            )

        return category.name

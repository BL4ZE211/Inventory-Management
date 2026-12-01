from sqlalchemy.orm import Session
from schema.categories import CreateCategory, Category as SchemaCategory
from models.categories import Categories
from fastapi import HTTPException, status
from repositories.CategoryRepository import CategoryRepository


class CategoriesService:

    def __init__(self, db: Session):
        self.repo = CategoryRepository(db)

    def get_categories(self, skip: int = 0, limit: int = 10):
        return self.repo.get_all(skip=skip, limit=limit)

    def create_category(self, category: CreateCategory):
        existing_category = self.repo.get_category_by_name(category.name.upper())

        if existing_category:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"{category.name} already exists"
            )

        new_category = Categories(**category.model_dump())
        new_category.name = new_category.name.upper()
        created_category = self.repo.create_category(new_category)

        return SchemaCategory.model_validate(created_category)

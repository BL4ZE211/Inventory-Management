from models.products import Products
from uuid import UUID
from sqlalchemy.orm import Session
from sqlalchemy import or_, func


class ProductRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_product_count(self, category_id: UUID):
        return self.db.query(Products).filter(Products.category_id == category_id).count()

    def get_product_by_name(self, product_name: str):
        return self.db.query(Products).filter(Products.name == product_name).filter(Products.is_active == True).first()

    def create(self, product: Products):
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_product_by_id(self, id: UUID):
        return self.db.query(Products).filter(Products.id == id).first()

    def update_product(self, product: Products):
        self.db.commit()
        self.db.refresh(product)
        return product

    def search_products(
        self,
        q=None,
        category_id=None,
        min_price=None,
        max_price=None,
        in_stock=None,
        skip=0,
        limit=10
    ):
        query = self.db.query(Products)

        if q:
            term = f"%{q.strip()}%"
            query = query.filter(
                or_(
                    Products.name.ilike(term),
                    Products.sku.ilike(term)
                )
            )

        if category_id is not None:
            query = query.filter(Products.category_id == category_id)

        if min_price is not None:
            query = query.filter(Products.price >= min_price)

        if max_price is not None:
            query = query.filter(Products.price <= max_price)

        if in_stock is not None:
            if in_stock:
                query = query.filter(Products.quantity > 0)
            else:
                query = query.filter(Products.quantity == 0)

        query = query.filter(Products.is_active == True)

        return query.offset(skip).limit(limit).all()

    def get_all_products(self, skip: int = 0, limit: int = 10):
        return self.db.query(Products).filter(Products.is_active == True).offset(skip).limit(limit).all()

    def get_total_products(self):
        return self.db.query(Products).filter(Products.is_active == True).count()

    def get_total_quantity(self):
        return self.db.query(
            func.coalesce(func.sum(Products.quantity), 0)
        ).scalar()

    def get_low_stock_products(self, skip: int = 0, limit: int = 10):
        return self.db.query(Products).filter(
            Products.is_active == True,
            Products.quantity > 0,
            Products.quantity <= Products.min_stock_level
        ).offset(skip).limit(limit).all()

    def get_low_stock_count(self):
        return self.db.query(Products).filter(
            Products.is_active == True,
            Products.quantity > 0,
            Products.quantity <= Products.min_stock_level
        ).count()

    def get_no_stock_products(self, skip: int = 0, limit: int = 10):
        return self.db.query(Products).filter(
            Products.is_active == True,
            Products.quantity <= 0
        ).offset(skip).limit(limit).all()

    def get_no_stock_count(self):
        return self.db.query(Products).filter(
            Products.is_active == True,
            Products.quantity <= 0
        ).count()

    def get_stock_eval(self):
        return self.db.query(
            func.coalesce(
                func.sum(Products.price * Products.quantity),
                0
            )
        ).scalar()

from schema.product import CreateProduct, productSummary
from sqlalchemy.orm import Session
from repositories.CategoryRepository import CategoryRepository
from repositories.ProductRepository import ProductRepository
from fastapi import HTTPException, status
from models.products import Products
from uuid import UUID
from schema.product import Product, UpdateProduct


class ProductService:

    def __init__(self, db):
        self.product_repo = ProductRepository(db)
        self.category_repo = CategoryRepository(db)

    def create_sku(self, category_id):
        count = self.product_repo.get_product_count(category_id)
        category = self.category_repo.get_category_name_by_id(category_id)
        sku = category[:3] + str(count + 1)
        return sku

    def create_product(self, product: CreateProduct):
        existing_product = self.product_repo.get_product_by_name(product.name)

        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"a product with name {product.name} already exists"
            )

        sku = self.create_sku(product.category_id)

        new_product = Products(**product.model_dump())
        new_product.sku = sku

        new_product = self.product_repo.create(new_product)

        return Product.model_validate(new_product)

    def get_product_by_id(self, id: UUID):
        product = self.product_repo.get_product_by_id(id)

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"product with id : {id} not found"
            )

        return Product.model_validate(product)

    def update_product(self, id: UUID, product: UpdateProduct):
        existing_product = self.product_repo.get_product_by_id(id)

        if existing_product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No product found with id : {id}"
            )

        updated_data = product.model_dump(exclude_unset=True)

        for key, value in updated_data.items():
            if hasattr(existing_product, key):
                setattr(existing_product, key, value)

        updated = self.product_repo.update_product(existing_product)
        return Product.model_validate(updated)

    def archive_product(self, id):
        existing_product = self.product_repo.get_product_by_id(id)

        if existing_product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No product found with id : {id}"
            )

        existing_product.is_active = False
        self.product_repo.update_product(existing_product)

        return Product.model_validate(existing_product)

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
        if min_price is not None and max_price is not None:
            if min_price > max_price:
                return []

        return self.product_repo.search_products(
            q=q,
            category_id=category_id,
            min_price=min_price,
            max_price=max_price,
            in_stock=in_stock,
            skip=skip,
            limit=limit
        )

    def get_all_products(self, skip: int = 0, limit: int = 10):
        return self.product_repo.get_all_products(skip=skip, limit=limit)

    def get_summary(self):
        total_products = self.product_repo.get_total_products()
        total_quantity = self.product_repo.get_total_quantity()
        low_stock = self.product_repo.get_low_stock_count()
        no_stock = self.product_repo.get_no_stock_count()

        return productSummary(
            total_products=total_products,
            total_quantity=total_quantity,
            low_stock=low_stock,
            out_of_stock=no_stock
        )

    def get_low_stock_products(self, skip: int = 0, limit: int = 10):
        return self.product_repo.get_low_stock_products(skip=skip, limit=limit)

    def get_out_of_stock_products(self, skip: int = 0, limit: int = 10):
        return self.product_repo.get_no_stock_products(skip=skip, limit=limit)

    def get_stock_eval(self):
        return {
            "total evaluation": self.product_repo.get_stock_eval()
        }

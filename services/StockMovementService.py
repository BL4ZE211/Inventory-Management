from repositories.ProductRepository import ProductRepository
from repositories.StockMovementRepository import StockMovementRepository
from sqlalchemy.orm import Session
from schema.stockMovements import CreateStockMovement, StockMovement as StockMovementResponse
from models.users import User
from models.StockMovements import StockMovements, MovementType
from fastapi import HTTPException, status
from uuid import UUID


class StockMovementService:

    def __init__(self, db: Session):
        self.product_repo = ProductRepository(db)
        self.stock_movement_repo = StockMovementRepository(db)

    def create_stock(self, stock_movement: CreateStockMovement, current_user):
        product = self.product_repo.get_product_by_id(stock_movement.product_id)

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No product found with id: {stock_movement.product_id}"
            )

        stock_movement_db = StockMovements(**stock_movement.model_dump())

        stock_movement_db.previous_quantity = product.quantity
        stock_movement_db.new_quantity = product.quantity + stock_movement_db.quantity
        stock_movement_db.user_id = current_user.id

        product.quantity = stock_movement_db.new_quantity

        stock_movement_db = self.stock_movement_repo.create_stock(stock_movement_db)

        return StockMovementResponse.model_validate(stock_movement_db)

    def remove_stock(self, stock_movement: CreateStockMovement, current_user):
        product = self.product_repo.get_product_by_id(stock_movement.product_id)

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No product found with id: {stock_movement.product_id}"
            )

        if stock_movement.quantity > product.quantity:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="The requested quantity is more than the quantity that we have"
            )

        stock_movement_db = StockMovements(**stock_movement.model_dump())

        stock_movement_db.previous_quantity = product.quantity
        stock_movement_db.new_quantity = product.quantity - stock_movement_db.quantity
        stock_movement_db.user_id = current_user.id

        product.quantity = stock_movement_db.new_quantity

        stock_movement_db = self.stock_movement_repo.create_stock(stock_movement_db)

        return StockMovementResponse.model_validate(stock_movement_db)

    def adjust_stock(self, stock_movement: CreateStockMovement, current_user):
        product = self.product_repo.get_product_by_id(stock_movement.product_id)

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No product found with id: {stock_movement.product_id}"
            )

        stock_movement_db = StockMovements(**stock_movement.model_dump())

        stock_movement_db.previous_quantity = product.quantity
        stock_movement_db.new_quantity = stock_movement_db.quantity
        stock_movement_db.user_id = current_user.id

        product.quantity = stock_movement_db.new_quantity

        stock_movement_db = self.stock_movement_repo.create_stock(stock_movement_db)

        return StockMovementResponse.model_validate(stock_movement_db)

    def get_stock_history(self, product_id: UUID, skip: int = 0, limit: int = 10):
        return self.stock_movement_repo.get_stock_history(product_id, skip=skip, limit=limit)

    def get_stock_movement(self, movement_type: MovementType, skip: int = 0, limit: int = 10):
        return self.stock_movement_repo.get_stock_movement(movement_type, skip=skip, limit=limit)

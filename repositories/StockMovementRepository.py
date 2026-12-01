from sqlalchemy.orm import Session
from models.StockMovements import StockMovements , MovementType
from uuid import UUID

class StockMovementRepository:

    def __init__(self , db : Session):
        self.db = db

    def create_stock(self , stock_movement : StockMovements):
        self.db.add(stock_movement)
        self.db.commit()
        self.db.refresh(stock_movement)

        return stock_movement

    def get_stock_history(
        self,
        product_id: UUID,
        skip: int = 0,
        limit: int = 10
    ):
        return (
            self.db.query(StockMovements)
            .filter(StockMovements.product_id == product_id)
            .order_by(StockMovements.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_stock_movement(
        self,
        movement_type: MovementType,
        skip: int = 0,
        limit: int = 10
    ):
        return (
            self.db.query(StockMovements)
            .filter(StockMovements.movement_type == movement_type)
            .order_by(StockMovements.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )
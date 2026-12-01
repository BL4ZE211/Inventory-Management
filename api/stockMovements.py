from fastapi import APIRouter, Depends , Request
from schema.stockMovements import CreateStockMovement, StockMovement, MovementType
from dependncies.services import get_stock_movement_service
from dependncies.permissions import STAFF_ACCESS, MANAGERS_ONLY
from uuid import UUID
from core.rate_limiter import limiter


router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.post("/stock-in", response_model=StockMovement)
@limiter.limit("20/min")
def add_stock(request : Request ,stock_movement: CreateStockMovement, service=Depends(get_stock_movement_service), current_user=Depends(STAFF_ACCESS)):
    return service.create_stock(stock_movement, current_user)


@router.post("/stock-out", response_model=StockMovement)
@limiter.limit("20/min")
def remove_stock(request : Request ,stock_movement: CreateStockMovement, service=Depends(get_stock_movement_service), current_user=Depends(STAFF_ACCESS)):
    return service.remove_stock(stock_movement, current_user)


@router.post("/stock-adjustment", response_model=StockMovement)
@limiter.limit("20/minute")
def stock_adjustment(request : Request ,stock_movement: CreateStockMovement, service=Depends(get_stock_movement_service), current_user=Depends(STAFF_ACCESS)):
    return service.adjust_stock(stock_movement, current_user)


@router.get("/{product_id}/history", response_model=list[StockMovement])
@limiter.limit("50/minute")
def get_stock_history(request : Request ,product_id: UUID, skip: int = 0, limit: int = 10, service=Depends(get_stock_movement_service), current_user=Depends(STAFF_ACCESS)):
    return service.get_stock_history(product_id, skip=skip, limit=limit)


@router.get("/stock-movement", response_model=list[StockMovement])
@limiter.limit("50/minute")
def get_stock_movement(request : Request ,movement_type: MovementType, skip: int = 0, limit: int = 10, service=Depends(get_stock_movement_service), current_user=Depends(MANAGERS_ONLY)):
    return service.get_stock_movement(movement_type, skip=skip, limit=limit)

from sqlalchemy.orm import Session
from database import get_db
from fastapi import Depends
from services import ProductService , CategoriesService , UsersService , StockMovementService

def get_product_service(db : Session = Depends(get_db)):
    return ProductService.ProductService(db)

def get_category_service(db : Session = Depends(get_db)):
    return CategoriesService.CategoriesService(db)

def get_user_service(db : Session = Depends(get_db)):
    return UsersService.UsersService(db)

def get_stock_movement_service(db: Session = Depends(get_db)):
    return StockMovementService.StockMovementService(db)


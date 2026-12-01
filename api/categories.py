from fastapi import APIRouter, Depends , Request
from dependncies.services import get_category_service
from schema.categories import CreateCategory, Category
from oauth import get_current_user
from dependncies.permissions import MANAGERS_ONLY
from core.rate_limiter import limiter


router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/", response_model=list[Category])
@limiter.limit("30/minute")
def get_categories(request : Request , skip: int = 0, limit: int = 10, current_user=Depends(get_current_user), service=Depends(get_category_service) ):
    return service.get_categories(skip=skip, limit=limit)


@router.post("/", response_model=Category)
@limiter.limit("60/second")
def create_category(request : Request ,category: CreateCategory, current_user=Depends(MANAGERS_ONLY), service=Depends(get_category_service)):
    return service.create_category(category)

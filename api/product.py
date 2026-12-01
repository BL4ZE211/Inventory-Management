from fastapi import APIRouter, Depends , Request
from schema.product import CreateProduct, UpdateProduct, Product
from dependncies.permissions import MANAGERS_ONLY, ADMIN_ONLY, STAFF_ACCESS
from dependncies.services import get_product_service
from uuid import UUID
from core.rate_limiter import limiter


router = APIRouter(prefix="/product", tags=["product"])

@limiter.limit("30/minute")
@router.post("/", response_model=Product)
def create_product(request : Request ,product: CreateProduct, current_user=Depends(MANAGERS_ONLY), service=Depends(get_product_service)):
    return service.create_product(product)

@limiter.limit("45/minute")
@router.get("/search", response_model=list[Product])
def search_products(
    request : Request ,
    q: str | None = None,
    category_id: UUID | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    in_stock: bool | None = None,
    skip: int = 0,
    limit: int = 10,
    service=Depends(get_product_service),
    current_user=Depends(STAFF_ACCESS)
):
    return service.search_products(
        q=q,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        in_stock=in_stock,
        skip=skip,
        limit=limit
    )


@router.get("/summary")
@limiter.limit("20/minute")
def get_summary(request : Request ,service=Depends(get_product_service), current_user=Depends(MANAGERS_ONLY)):
    return service.get_summary()


@router.get("/low-stock", response_model=list[Product])
@limiter.limit("30/minute")
def get_low_stock_products(request : Request ,skip: int = 0, limit: int = 10, service=Depends(get_product_service), current_user=Depends(MANAGERS_ONLY)):
    return service.get_low_stock_products(skip=skip, limit=limit)


@router.get("/out-of-stock", response_model=list[Product])
@limiter.limit("30/minute")
def get_out_of_stock_products(request : Request ,skip: int = 0, limit: int = 10, service=Depends(get_product_service), current_user=Depends(MANAGERS_ONLY)):
    return service.get_out_of_stock_products(skip=skip, limit=limit)


@router.get("/stock-eval")
@limiter.limit("20/minute")
def get_stock_eval(request : Request ,service=Depends(get_product_service), current_user=Depends(MANAGERS_ONLY)):
    return service.get_stock_eval()


@router.get("/{id}", response_model=Product)
@limiter.limit("100/minute")
def get_product_by_id(request : Request ,id: UUID, service=Depends(get_product_service), current_user=Depends(STAFF_ACCESS)):
    return service.get_product_by_id(id)


@router.put("/{id}", response_model=Product)
@limiter.limit("30/minute")
def update_product(request : Request ,id: UUID, product: UpdateProduct, service=Depends(get_product_service), current_user=Depends(MANAGERS_ONLY)):
    return service.update_product(id, product)


@router.patch("/{id}/archive", response_model=Product)
@limiter.limit("20/minute")
def archive_product(request : Request ,id: UUID, service=Depends(get_product_service), current_user=Depends(ADMIN_ONLY)):
    return service.archive_product(id)


@router.get("/", response_model=list[Product])
@limiter.limit("100/minute")
def get_all_products(request : Request ,skip: int = 0, limit: int = 10, service=Depends(get_product_service)):
    return service.get_all_products(skip=skip, limit=limit)

from fastapi import FastAPI, APIRouter
from database import Base, engine
from slowapi import Limiter
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

from core.rate_limiter import limiter

# Import ALL models before create_all
from models.users import User
from models.categories import Categories
from models.products import Products
from models.StockMovements import StockMovements

from api import users, categories, product, stockMovements

Base.metadata.create_all(bind=engine)

app = FastAPI()
api_v1 = APIRouter(prefix="/api/v1")

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(SlowAPIMiddleware)

api_v1.include_router(users.router)
api_v1.include_router(categories.router)
api_v1.include_router(product.router)
api_v1.include_router(stockMovements.router)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://inventory-management-frontend-n0t1p9dcr-bl-4-ze1.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_v1)

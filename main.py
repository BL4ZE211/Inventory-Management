import os

from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from database import Base, engine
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

# ---- Rate limiting ----
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

# ---- Routers ----
api_v1.include_router(users.router)
api_v1.include_router(categories.router)
api_v1.include_router(product.router)
api_v1.include_router(stockMovements.router)

# ---- CORS (added last so it is the outermost middleware) ----
# Extra origins, comma-separated, set on Render, e.g.:
# CORS_ORIGINS=https://your-production-domain.vercel.app,https://yourcustomdomain.com

app.include_router(api_v1)


@app.get("/health")
def health():
    return {"status": "ok"}
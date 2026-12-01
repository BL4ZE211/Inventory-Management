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

# ---- Response headers ----
@app.middleware("http")
async def set_referrer_policy(request, call_next):
    response = await call_next(request)
    response.headers["Referrer-Policy"] = "no-referrer"
    return response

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
extra_origins = [
    o.strip().rstrip("/")
    for o in os.getenv("CORS_ORIGINS", "").split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://inventory-management-frontend-n0t1p9dcr-bl-4-ze1.vercel.app",
        *extra_origins,
    ],
    # Matches Vercel preview deployments for this project
    allow_origin_regex=r"https://inventory-management-frontend(-[a-z0-9]+)*-bl-4-ze1\.vercel\.app",
    allow_credentials=False,  # token goes in the Authorization header, not cookies
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_v1)


@app.get("/health")
def health():
    return {"status": "ok"}
<<<<<<< HEAD
# Inventory Management System – Backend

A RESTful backend application for managing inventory operations, built using **FastAPI**, **SQLAlchemy**, and **PostgreSQL**. The application provides APIs for user authentication with role-based access control, product and category management, stock operations, inventory analytics, and stock movement history.

## 🚀 Tech Stack

- **Python 3.14+** – Backend programming language
- **FastAPI** – REST API framework
- **PostgreSQL** – Relational database (`psycopg[binary]`)
- **SQLAlchemy** – Database ORM
- **Pydantic** – Data validation and serialization
- **python-jose & passlib (bcrypt)** – JWT authentication and password hashing
- **slowapi** – IP-based API rate limiting
- **Uvicorn** – ASGI server
- **uv** – Python package and environment manager

## ✨ Features

### 1. Authentication & Role-Based Access Control (RBAC)

- User registration and login with JWT Bearer token authentication.
- Update user details and change user password.
- Password hashing using `bcrypt`.
- Role-based access control with three roles: `admin`, `manager`, and `staff`.
- Endpoint-level permission dependencies (`ADMIN_ONLY`, `MANAGERS_ONLY`, `STAFF_ACCESS`).

### 2. Rate Limiting

- IP-based rate limiting across API endpoints using `slowapi` (`get_remote_address`).
- Configured via `SlowAPIMiddleware` and `RateLimitExceeded` exception handling in `main.py`.

### 3. Category Management

- Create and list product categories with UUID identifiers.
- Pagination support (`skip`, `limit`).

### 4. Product Management & Analytics

- Create, retrieve, update, and archive (soft-delete via `is_active`) products.
- Automatic SKU generation based on category prefix and product count.
- Search and filter products by query (`q`), `category_id`, `min_price`, `max_price`, and `in_stock` status with pagination.
- Inventory reporting endpoints:
  - Inventory summary (`total_products`, `total_quantity`, `low_stock`, `out_of_stock`).
  - Low-stock and out-of-stock product listings.
  - Total stock valuation (`stock-eval`).

### 5. Stock Management & Movement History

- Perform `IN` (`stock-in`), `OUT` (`stock-out`), and `ADJUSTMENT` (`stock-adjustment`) stock operations.
- Automatically record `previous_quantity`, `new_quantity`, `movement_type`, `reason`, `user_id`, and timestamp.
- Retrieve stock movement history per product or filter movements by `movement_type`.

## 📁 Project Structure

```text
inventory management/
├── api/
│   ├── categories.py          # Category routes (/api/v1/categories)
│   ├── product.py             # Product & analytics routes (/api/v1/product)
│   ├── stockMovements.py      # Inventory & stock movement routes (/api/v1/inventory)
│   └── users.py               # User auth & management routes (/api/v1/users)
│
├── core/
│   └── rate_limiter.py        # slowapi Limiter configuration (by client IP)
│
├── dependncies/
│   ├── permissions.py         # Role-based access dependencies
│   └── services.py            # Service dependency providers
│
├── models/
│   ├── categories.py          # Categories SQLAlchemy model
│   ├── products.py            # Products SQLAlchemy model
│   ├── StockMovements.py      # StockMovements SQLAlchemy model & MovementType enum
│   └── users.py               # User SQLAlchemy model & UserRole enum
│
├── repositories/
│   ├── CategoryRepository.py
│   ├── ProductRepository.py
│   ├── StockMovementRepository.py
│   └── UserRepository.py
│
├── schema/
│   ├── categories.py          # Category Pydantic schemas
│   ├── product.py             # Product Pydantic schemas
│   ├── stockMovements.py      # Stock movement Pydantic schemas
│   └── users.py               # User & token Pydantic schemas
│
├── services/
│   ├── CategoriesService.py
│   ├── ProductService.py
│   ├── StockMovementService.py
│   └── UsersService.py
│
├── database.py                # SQLAlchemy engine, session, and Base setup
├── main.py                    # FastAPI app initialization and /api/v1 router setup
├── oauth.py                   # JWT creation, verification, and current user dependency
├── utils.py                   # Password hashing and verification helpers
├── seedproducts.py            # Helper script to seed sample products via API
├── test/
│   └── rate_limiter_test.py   # Rate limiter tests
├── pyproject.toml             # Project metadata and dependencies
├── uv.lock                    # Locked dependency graph
├── .python-version            # Python version specification (3.14)
├── .env                       # Environment variables (not committed)
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.14+
- PostgreSQL
- Git
- [uv](https://docs.astral.sh/uv/) (Python package manager)

### 1. Clone the Repository

```bash
git clone <YOUR_BACKEND_REPOSITORY_URL>
cd "inventory management"
```

### 2. Install Dependencies & Create Virtual Environment

Using `uv`:

```bash
uv sync
```

*(Optional)* To activate the virtual environment manually:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
DATABASEURL=postgresql+psycopg://username:password@localhost:5432/inventory_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Replace the database credentials and secret key with your own values. Make sure not to commit `.env` to version control.

### 4. Run the Application

```bash
uv run uvicorn main:app --reload
```

Database tables are automatically created on startup via `Base.metadata.create_all(bind=engine)` in `main.py`.

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 5. (Optional) Seed Sample Products

With the server running, you can populate sample products using `seedproducts.py` (update the `TOKEN` and category UUIDs in `seedproducts.py` first):

```bash
uv run python seedproducts.py
```

## 📚 API Documentation & Endpoints

FastAPI automatically generates interactive API documentation. Once the application is running, access:

| Documentation  | URL                                |
| -------------- | ---------------------------------- |
| Swagger UI     | http://127.0.0.1:8000/docs         |
| ReDoc          | http://127.0.0.1:8000/redoc        |
| OpenAPI Schema | http://127.0.0.1:8000/openapi.json |

All API routes are prefixed with `/api/v1`.

### Users (`/api/v1/users`)

| Method | Endpoint                         | Description                          | Access        |
| ------ | -------------------------------- | ------------------------------------ | ------------- |
| POST   | `/api/v1/users/register`         | Register a new user                  | Public        |
| POST   | `/api/v1/users/login`            | Authenticate and receive JWT token   | Public        |
| GET    | `/api/v1/users/`                 | List all users (paginated)           | Admin         |
| POST   | `/api/v1/users/test`             | Verify token and return user details | Authenticated |
| PUT    | `/api/v1/users/update/{id}`      | Update user details                  | Authenticated |
| PUT    | `/api/v1/users/update_password`  | Update current user password         | Authenticated |

### Categories (`/api/v1/categories`)

| Method | Endpoint              | Description                | Access         |
| ------ | --------------------- | -------------------------- | -------------- |
| GET    | `/api/v1/categories/` | List categories (paginated)| Authenticated  |
| POST   | `/api/v1/categories/` | Create a new category      | Manager, Admin |

### Products (`/api/v1/product`)

| Method | Endpoint                         | Description                                       | Access                |
| ------ | -------------------------------- | ------------------------------------------------- | --------------------- |
| GET    | `/api/v1/product/`               | List all products (paginated)                     | Public                |
| POST   | `/api/v1/product/`               | Create a product (auto-generates SKU)             | Manager, Admin        |
| GET    | `/api/v1/product/search`         | Search & filter products (`q`, price, stock, etc.)| Staff, Manager, Admin |
| GET    | `/api/v1/product/summary`        | Get inventory summary counts                      | Manager, Admin        |
| GET    | `/api/v1/product/low-stock`      | List low-stock products                           | Manager, Admin        |
| GET    | `/api/v1/product/out-of-stock`   | List out-of-stock products                        | Manager, Admin        |
| GET    | `/api/v1/product/stock-eval`     | Get total stock valuation                         | Manager, Admin        |
| GET    | `/api/v1/product/{id}`           | Get product details by ID                         | Staff, Manager, Admin |
| PUT    | `/api/v1/product/{id}`           | Update product details                            | Manager, Admin        |
| PATCH  | `/api/v1/product/{id}/archive`   | Archive (soft-delete) a product                   | Admin                 |

### Inventory & Stock Movements (`/api/v1/inventory`)

| Method | Endpoint                              | Description                             | Access                |
| ------ | ------------------------------------- | --------------------------------------- | --------------------- |
| POST   | `/api/v1/inventory/stock-in`          | Record incoming stock                   | Staff, Manager, Admin |
| POST   | `/api/v1/inventory/stock-out`         | Record outgoing stock                   | Staff, Manager, Admin |
| POST   | `/api/v1/inventory/stock-adjustment`  | Adjust product stock quantity           | Staff, Manager, Admin |
| GET    | `/api/v1/inventory/{product_id}/history` | Get stock movement history for product | Staff, Manager, Admin |
| GET    | `/api/v1/inventory/stock-movement`    | Filter movements by `movement_type`     | Manager, Admin        |

## 🔐 Environment Variables

| Variable                      | Description                                             |
| ----------------------------- | ------------------------------------------------------- |
| `DATABASEURL`                 | PostgreSQL database connection URL                      |
| `SECRET_KEY`                  | Secret key used to sign and verify JWT tokens           |
| `ALGORITHM`                   | JWT signing algorithm (e.g., `HS256`)                   |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token expiration duration in minutes             |

## 🗄️ Database

The application uses PostgreSQL with UUID primary keys across all core entities:

- `users` – User accounts, hashed passwords, and roles (`admin`, `manager`, `staff`)
- `categories` – Product categories
- `products` – Products with unique `sku`, `price`, `quantity`, `min_stock_level`, and `is_active`
- `stock_movements` – Audit trail of `IN`, `OUT`, and `ADJUSTMENT` movements with `previous_quantity`, `new_quantity`, `reason`, and `user_id`

## 🛠️ Future Improvements

- Automated test suite using `pytest`.
- Database schema migrations using Alembic.
- Low-stock alerts and notifications.
- Docker-based deployment setup.
=======
# Inventory-Management
>>>>>>> ef80bf86d1aa0c89e5efa18c0620d75726f302fe

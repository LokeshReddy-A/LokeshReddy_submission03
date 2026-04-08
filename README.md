# Assignment 03 - Product Management API with PostgreSQL

## Objective

Extend Assignment 02 to replace in-memory storage with a PostgreSQL database using SQLAlchemy ORM, with full CRUD operations, filtering, pagination, sorting, and soft deletes.

---

## Project Structure

```
LokeshReddy_submission03/
├── app/
│   ├── __init__.py
│   ├── main.py         → API routes and FastAPI app
│   ├── database.py     → DB connection, engine, session, get_db()
│   ├── models.py       → SQLAlchemy ORM table model
│   ├── schemas.py      → Pydantic request/response models
│   └── crud.py         → All database operations
├── .env                → Database credentials (not committed to git)
├── requirements.txt    → Project dependencies
└── README.md
```

---

## Requirements

```
fastapi==0.135.3
uvicorn==0.24.0
sqlalchemy==2.0.49
psycopg2-binary==2.9.11
python-dotenv==1.0.0
pydantic==2.12.5
```

> **Note:** These versions are required for Python 3.14 compatibility. Earlier versions of pydantic and sqlalchemy do not support Python 3.14.

---

## Setup Instructions

### 1. Install dependencies

```bash
python -m uv pip install -r requirements.txt
```

### 2. Create the PostgreSQL database

Open pgAdmin and create a new database called `productsdb`:
- Right-click **Databases** → **Create** → **Database**
- Name: `productsdb` → Save

### 3. Configure environment variables

Edit the `.env` file with your PostgreSQL credentials:

```
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/productsdb
```

### 4. Run the server

```bash
python -m uvicorn app.main:app --reload
```

### 5. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

> The `products` table is auto-created in PostgreSQL on first startup — no manual SQL needed.

---

## Database Schema

### products table

| Column      | Type      | Constraints                 |
|-------------|-----------|-----------------------------|
| id          | Integer   | Primary Key, Auto-increment |
| name        | String    | Not Null, max 100 chars     |
| description | String    | Nullable                    |
| price       | Float     | Not Null, must be > 0       |
| quantity    | Integer   | Default 0                   |
| category    | String    | Not Null                    |
| is_deleted  | Boolean   | Default False (soft delete) |
| created_at  | DateTime  | Auto-set on create          |
| updated_at  | DateTime  | Auto-updated on change      |

### Valid Categories
- Electronics
- Books
- Clothing
- Food

---

## API Endpoints

### CREATE
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/products/` | Create a new product |

### READ
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products/` | Get all products (pagination) |
| GET | `/products/{product_id}` | Get product by ID |
| GET | `/products/search/` | Search by name and/or category |
| GET | `/products/filter/` | Filter by price range |
| GET | `/products/filter-advanced/` | Combined filtering |
| GET | `/products/sorted/` | Get products sorted by field |
| GET | `/products/alerts/low-stock/` | Products with quantity < 5 |

### UPDATE
| Method | Endpoint | Description |
|--------|----------|-------------|
| PUT | `/products/{product_id}` | Update a product (partial) |

### DELETE
| Method | Endpoint | Description |
|--------|----------|-------------|
| DELETE | `/products/{product_id}` | Soft delete a product |

---

## Query Parameters

### GET /products/
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| skip | int | 0 | Number of records to skip |
| limit | int | 10 | Max records to return (max 100) |

### GET /products/search/
| Parameter | Type | Description |
|-----------|------|-------------|
| name | string | Case-insensitive name search |
| category | string | Filter by category |

### GET /products/filter/
| Parameter | Type | Description |
|-----------|------|-------------|
| min_price | float | Minimum price |
| max_price | float | Maximum price |

### GET /products/sorted/
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| sort_by | string | name | Field: name, price, quantity, created_at |
| order | string | asc | asc or desc |

---

## Features Implemented

- [x] PostgreSQL integration via SQLAlchemy ORM
- [x] CRUD operations
- [x] Pydantic v2 request/response validation
- [x] Pagination with skip/limit
- [x] Search by name (case-insensitive)
- [x] Filter by category
- [x] Filter by price range
- [x] Advanced combined filtering
- [x] Sorting by field and order
- [x] Low stock alerts (quantity < 5)
- [x] Soft deletes (is_deleted flag)
- [x] Database transactions with rollback on error
- [x] Dependency injection with get_db()
- [x] Proper HTTP status codes (200, 201, 204, 404, 422)
- [x] Auto table creation on startup

---

## HTTP Status Codes Used

| Code | Meaning |
|------|---------|
| 200 | OK - successful GET |
| 201 | Created - successful POST |
| 204 | No Content - successful PUT/DELETE |
| 404 | Not Found - product doesn't exist |
| 422 | Unprocessable Entity - validation error |

# FastAPI + SQLAlchemy Project

A basic FastAPI application with SQLAlchemy ORM integration for database operations.

## Project Structure

```
├── app/
│   ├── __init__.py          # Package initialization
│   ├── main.py              # FastAPI routes
│   ├── database.py          # Database connection & session management
│   ├── models.py            # SQLAlchemy ORM models
│   ├── schemas.py           # Pydantic request/response schemas
│   └── crud.py              # Create, Read, Update, Delete operations
├── .env                     # Environment variables (DB credentials)
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your database in `.env`:
   ```
   DATABASE_URL=postgresql://YOURUSERNAME:YOURPASSWORD@localhost:5432/productsdb

   ```

3. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

4. Access the API at `http://localhost:8000`
5. API documentation at `http://localhost:8000/docs`

## Available Endpoints

- `POST /items/` - Create a new item
- `GET /items/{item_id}` - Get an item by ID
- `GET /items/` - List all items (with pagination)

from fastapi import FastAPI, HTTPException, Query, Path, Depends
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import engine, get_db, Base
from app.schemas import ProductCreate, ProductUpdate, ProductResponse, Category
import app.crud as crud

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management API - PostgreSQL")


# ─────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────

@app.post("/products/", response_model=ProductResponse, status_code=201)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product."""
    return crud.create(db, product)


# ─────────────────────────────────────────
# READ (static routes first)
# ─────────────────────────────────────────

@app.get("/products/search/", response_model=List[ProductResponse])
def search_products(
    name:     Optional[str]      = None,
    category: Optional[Category] = None,
    db:       Session            = Depends(get_db)
):
    """Search products by name and/or category."""
    results = crud.filter_advanced(db, category=category.value if category else None)

    if name:
        results = [p for p in results if name.lower() in p.name.lower()]

    if not results:
        raise HTTPException(status_code=404, detail="No products found")
    return results


@app.get("/products/filter/", response_model=List[ProductResponse])
def filter_by_price(
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db:        Session         = Depends(get_db)
):
    """Filter products by price range."""
    if min_price is None and max_price is None:
        raise HTTPException(status_code=400, detail="Provide min_price or max_price")

    results = crud.filter_by_price(
        db,
        min_price=min_price if min_price is not None else 0,
        max_price=max_price if max_price is not None else float("inf")
    )
    if not results:
        raise HTTPException(status_code=404, detail="No products found in price range")
    return results


@app.get("/products/filter-advanced/", response_model=List[ProductResponse])
def filter_advanced(
    category:     Optional[Category] = None,
    min_price:    Optional[float]    = None,
    max_price:    Optional[float]    = None,
    min_quantity: Optional[int]      = None,
    db:           Session            = Depends(get_db)
):
    """Combined advanced filtering."""
    results = crud.filter_advanced(
        db,
        category=category.value if category else None,
        min_price=min_price,
        max_price=max_price,
        min_quantity=min_quantity
    )
    if not results:
        raise HTTPException(status_code=404, detail="No products match the filters")
    return results


@app.get("/products/sorted/", response_model=List[ProductResponse])
def get_sorted_products(
    sort_by: str     = Query("name", pattern="^(name|price|quantity|created_at)$"),
    order:   str     = Query("asc",  pattern="^(asc|desc)$"),
    db:      Session = Depends(get_db)
):
    """Get all products sorted by a field."""
    return crud.get_sorted(db, sort_by=sort_by, order=order)


@app.get("/products/alerts/low-stock/", response_model=List[ProductResponse])
def low_stock_alert(db: Session = Depends(get_db)):
    """Return products with quantity less than 5."""
    results = crud.get_low_stock(db)
    if not results:
        raise HTTPException(status_code=404, detail="No low stock products")
    return results


@app.get("/products/", response_model=List[ProductResponse])
def get_all_products(
    skip:  int     = Query(default=0,  ge=0),
    limit: int     = Query(default=10, gt=0, le=100),
    db:    Session = Depends(get_db)
):
    """Get all products with pagination."""
    return crud.get_all(db, skip=skip, limit=limit)


# ─────────────────────────────────────────
# Dynamic routes last
# ─────────────────────────────────────────

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Get a single product by ID."""
    product = crud.get_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    return product


@app.put("/products/{product_id}", status_code=204)
def update_product(
    product_data: ProductUpdate,
    product_id:   int     = Path(..., gt=0),
    db:           Session = Depends(get_db)
):
    """Update a product."""
    updated = crud.update(db, product_id, product_data)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Soft delete a product."""
    deleted = crud.delete(db, product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from typing import List, Optional
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate


def create(db: Session, product: ProductCreate) -> Product:
    """Create a new product in the database."""
    db_product = Product(**product.model_dump())
    try:
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
    except Exception as e:
        db.rollback()
        raise e
    return db_product


def get_by_id(db: Session, product_id: int) -> Optional[Product]:
    """Get a single active product by ID."""
    return db.query(Product).filter(
        Product.id == product_id,
        Product.is_deleted == False
    ).first()


def get_all(db: Session, skip: int = 0, limit: int = 10) -> List[Product]:
    """Get all active products with pagination."""
    return db.query(Product).filter(
        Product.is_deleted == False
    ).offset(skip).limit(limit).all()


def search_by_name(db: Session, name: str) -> List[Product]:
    """Search active products by name (case-insensitive)."""
    return db.query(Product).filter(
        Product.name.ilike(f"%{name}%"),
        Product.is_deleted == False
    ).all()


def filter_by_category(db: Session, category: str) -> List[Product]:
    """Filter active products by category."""
    return db.query(Product).filter(
        Product.category == category,
        Product.is_deleted == False
    ).all()


def filter_by_price(db: Session, min_price: float, max_price: float) -> List[Product]:
    """Filter active products by price range."""
    return db.query(Product).filter(
        Product.price >= min_price,
        Product.price <= max_price,
        Product.is_deleted == False
    ).all()


def filter_advanced(
    db: Session,
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_quantity: Optional[int] = None,
) -> List[Product]:
    """Combined dynamic filtering."""
    query = db.query(Product).filter(Product.is_deleted == False)

    if category:
        query = query.filter(Product.category == category)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    if min_quantity is not None:
        query = query.filter(Product.quantity >= min_quantity)

    return query.all()


def get_sorted(db: Session, sort_by: str = "name", order: str = "asc") -> List[Product]:
    """Get all active products sorted by a field."""
    sort_column = getattr(Product, sort_by)
    sort_order  = desc(sort_column) if order == "desc" else asc(sort_column)
    return db.query(Product).filter(
        Product.is_deleted == False
    ).order_by(sort_order).all()


def get_low_stock(db: Session) -> List[Product]:
    """Return active products with quantity less than 5."""
    return db.query(Product).filter(
        Product.quantity < 5,
        Product.is_deleted == False
    ).all()


def update(db: Session, product_id: int, product: ProductUpdate) -> Optional[Product]:
    """Update an existing product."""
    db_product = get_by_id(db, product_id)
    if not db_product:
        return None
    try:
        for field, value in product.model_dump(exclude_unset=True).items():
            setattr(db_product, field, value)
        db.commit()
        db.refresh(db_product)
    except Exception as e:
        db.rollback()
        raise e
    return db_product


def delete(db: Session, product_id: int) -> bool:
    """Soft delete a product by ID."""
    db_product = get_by_id(db, product_id)
    if not db_product:
        return False
    try:
        db_product.is_deleted = True
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    return True

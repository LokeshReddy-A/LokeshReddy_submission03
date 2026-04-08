from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name        = Column(String(100), nullable=False)
    description = Column(String, nullable=True)
    price       = Column(Float, nullable=False)
    quantity    = Column(Integer, default=0)
    category    = Column(String, nullable=False)
    is_deleted  = Column(Boolean, default=False)           # soft delete
    created_at  = Column(DateTime(timezone=True), server_default=func.now())
    updated_at  = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

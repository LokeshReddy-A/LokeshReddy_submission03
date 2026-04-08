from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class Category(str, Enum):
    electronics = "Electronics"
    books       = "Books"
    clothing    = "Clothing"
    food        = "Food"


class ProductCreate(BaseModel):
    name:        str           = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price:       float         = Field(..., gt=0)
    quantity:    int           = Field(default=0, ge=0)
    category:    Category


class ProductUpdate(BaseModel):
    name:        Optional[str]      = Field(None, min_length=1, max_length=100)
    description: Optional[str]      = None
    price:       Optional[float]    = Field(None, gt=0)
    quantity:    Optional[int]      = Field(None, ge=0)
    category:    Optional[Category] = None


class ProductResponse(BaseModel):
    id:          int
    name:        str
    description: Optional[str]
    price:       float
    quantity:    int
    category:    Category
    created_at:  datetime
    updated_at:  datetime

    model_config = {"from_attributes": True}

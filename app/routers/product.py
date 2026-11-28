from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from app.services import product as product_service


router = APIRouter(
    prefix = "/api/products",
    tags = ["Products"]
)

#create product
@router.post("/",response_model=ProductResponse,status_code=201)
def create_product(
        product:ProductCreate,
        db: Session = Depends(get_db)
):
    return product_service.create_product(db,product)
@router.get("/",response_model=list[ProductResponse])
def get_products(db:Session=Depends(get_db)):

    return product_service.get_all_products(db)
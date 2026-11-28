from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

#create product
def create_product(db:Session,product_data:ProductCreate):
    new_product = Product(**product_data.model_dump())

    db.add(new_product)

    db.commit()

    db.refresh(new_product)

    return new_product

# get all products
def get_all_products(db:Session):

    return db.query(Product).all()
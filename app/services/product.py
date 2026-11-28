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

# get single product
def get_product_by_id(db:Session,product_id:int):
    return db.query(Product).filter(
        Product.id==product_id
    ).first()

#update product
def update_product(db:Session,product_id:int,product_data:ProductUpdate):
    product = get_product_by_id(db,product_id)

    if not product:
        return None 
    update_data = product_data.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(product,key,value)
    db.commit()

    db.refresh(product)

    return product
#delete the product

def delete_product(db:Session,product_id:int):
    product = get_product_by_id(db,product_id)

    if not product:
        return None

    db.delete(product)

    db.commit()

    return product
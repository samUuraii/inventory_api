from sqlalchemy.orm import Session
from . import models, schemas
from typing import Optional, List

#NOTE: ---------------------------------Products-------------------------------------------------------
def create_product(db: Session, product: schemas.ProductCreate):
    new_product = models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_products(
        db: Session, 
        skip: int = 0, 
        limit: int = 100,
        name: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        category_id: Optional[int] = None,
        supplier_id: Optional[int] = None
    ) -> List[models.Product]:
    query = db.query(models.Product)

    if name:
        query = query.filter(models.Product.name.ilike(f"%{name}%"))
    if min_price is not None:
        query = query.filter(models.Product.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Product.price <= max_price)
    if category_id is not None:
        query = query.filter(models.Product.category_id == category_id)
    if supplier_id is not None:
        query = query.filter(models.Product.supplier_id == supplier_id)

    return query.offset(skip).limit(limit).all()

def update_product(db: Session, product_id: int, updated_data: schemas.ProductCreate):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product:
        for key, value in updated_data.model_dump().items():
            setattr(product, key, value)
        db.commit()
        db.refresh(product)
    return product

def delete_product (db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product:
        db.delete(product)
        db.refresh(product)
    return product

#NOTE: ---------------------------------Categories-------------------------------------------------------
def create_category(db: Session, category: schemas.CategoryCreate):
    new_category = models.Category(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

#NOTE: ---------------------------------Suppliers-------------------------------------------------------
def create_supplier(db: Session, supplier: schemas.SupplierCreate):
    new_supplier = models.Supplier(**supplier.model_dump())
    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)
    return new_supplier
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, database
from typing import Optional, List
from app.security import verify_token

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=schemas.ProductResponse, dependencies=[Depends(verify_token)])
def create_product(product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    return crud.create_product(db, product)

@router.get("/", response_model=list[schemas.ProductResponse], dependencies=[Depends(verify_token)])
def get_products(
    skip: int = 0,
    limit: int = 100,
    name: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    category_id: Optional[int] = None,
    supplier_id: Optional[int] = None,
    db: Session = Depends(database.get_db),
    sort_by: Optional[str] = None,
    sort_order: str = "asc" #"asc" or "desc"
    ):
    return crud.get_products(
        db, skip, limit, name, min_price, max_price, category_id, supplier_id, sort_by, sort_order
    )



@router.put("/{product_id}", response_model=schemas.ProductResponse)
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    updated = crud.update_product(db, product_id, product)
    if not update_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@router.delete("/{product_id}", dependencies=[Depends(verify_token)])
def delete_product(product_id: int, db: Session = Depends(database.get_db)):
    deleted = crud.delete_product(db, product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully."}
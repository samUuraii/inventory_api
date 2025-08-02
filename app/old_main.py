from fastapi import FastAPI, Depends, HTTPException, Query
from . import models, schemas
from .database import engine, get_db
from sqlalchemy.orm import Session, joinedload
from typing import Optional, List


#Loops through all subclasses of Base (like Product, Category), Create all tables in the database if they doesn't exist
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Inventory API is running!"}

# CREATE Product
@app.post("/product/new", response_model=schemas.ProductResponse) #Response model make sure that the response follows the wanted JSON format
def createProduct(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    new_product = models.Product(
        name=product.name,
        price=product.price,
        quantity=product.quantity,
        category_id=product.category_id,
        supplier_id=product.supplier_id
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

#Create Category
@app.post("/category/new", response_model=schemas.CategoryResponse)
def createCategory(request: schemas.CategoryCreate, db: Session = Depends(get_db)):
    #Check if Category already exists
    existing_category = db.query(models.Category).filter(models.Category.name == request.name).first()
    if existing_category:
        raise HTTPException(status_code=400, detail="Category already exists.")

    #Create new category
    new_category = models.Category(name=request.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

#Create Supplier
@app.post("/supplier/new", response_model=schemas.SupplierResponse)
def createSuppplier(request: schemas.SupplierCreate, db: Session = Depends(get_db)):
    #Check if Supplier already exists
    existing_supplier = db.query(models.Supplier).filter(models.Supplier.name == request.name).first()
    if existing_supplier:
        raise HTTPException(status_code=400, detail="Supplier already exists.")

    #Create new category
    new_supplier = models.Supplier(
        name=request.name, 
        contact_email=request.contact_email
    )
    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)
    return new_supplier

# GET PRODUCTS
@app.get("/products", response_model=List[schemas.ProductResponse])
def get_products(
    name: Optional[str] = Query(None, description="Filter by product name"),
    min_price: Optional[float] = Query(None, description="Minimum price"),
    max_price: Optional[float] = Query(None, description="Maximum price"),
    category_id: Optional[int] = Query(None, description="Category ID"),
    supplier_id: Optional[int] = Query(None, description="Supplier ID"),
    db: Session = Depends(get_db)

):
    query = db.query(models.Product).options(
        joinedload(models.Product.category), # Technicially does a JOIN
        joinedload(models.Product.supplier)
    ).limit(100) # adds a limit to 100 TOP

    # All filters stack together here ?category_id=2&min_price=200 etc
    if name:
        query = query.filter(models.Product.name.ilike(f"%{name}%")) # ilike lets you search case insensitive
    if min_price is not None:
        query = query.filter(models.Product.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Product.price <= max_price)
    if category_id is not None:
        query = query.filter(models.Product.category_id == category_id)
    if supplier_id is not None:
        query = query.filter(models.Product.supplier_id == supplier_id)

    return query.all()

#GET SUPPLIERS WITH PRODUCTS
@app.get("/suppliers", response_model=List[schemas.SupplierWithProducts])
def get_suppliers_with_products(db: Session = Depends(get_db)):
    suppliers = db.query(models.Supplier).options(
        joinedload(models.Supplier.products).joinedload(models.Product.category)).all()
    return suppliers

# ---------- GET CATEGORIES WITH PRODUCTS ----------
@app.get("/categories", response_model=List[schemas.CategoryWithProducts])
def get_categories_with_products(db: Session = Depends(get_db)):
    categories = db.query(models.Category).options(
        joinedload(models.Category.products).joinedload(models.Product.supplier)
    ).all()
    return categories

# ---------- UPDATE PRODUCT ----------
@app.put("/products/{product_id}", response_model=schemas.ProductResponse)
def update_product(product_id: int, updated_product: schemas.ProductCreate, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    #Update fields
    product.name = updated_product.name # type: ignore
    product.price = updated_product.price # type: ignore
    product.quantity = updated_product.quantity # type: ignore
    product.category_id = updated_product.category_id # type: ignore
    product.supplier_id = updated_product.supplier_id # type: ignore

    db.commit()
    db.refresh(product)

    return product

# ---------- DELETE PRODUCT ----------
@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(product)
    db.commit()

    return {"message": f"Product with ID {product_id} deleted successfully"}
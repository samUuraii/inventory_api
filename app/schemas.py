# This script validates the JSON Body to create the models

from pydantic import BaseModel
from typing import Optional, List


#-----------------------CATEGORY---------------------------------------------
#WHen using BaseModel, no need to create a constructor. it gets auto-created with all the attributes you add for you
class CategoryBase(BaseModel): 
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True

#-----------------------SUPPLIER---------------------------------------------
class SupplierBase(BaseModel):
    name: str
    contact_email: str

class SupplierCreate(SupplierBase):
    pass

class SupplierResponse(SupplierBase):
    id: int

    class Config:
        from_attributes = True

# Product Base
#BaseModel from pydantic helps validate and serialize python objects(ALL BUILT-IN). It validates JSON against
#The given class ProductBase schema, and it serialize outgoing response by serializing python objects into JSON
class ProductBase(BaseModel): 
    name: str
    price: float
    quantity: int
    #category_id: int
    #supplier_id: int

#Use for incoming requests when creating a product while inheriting all validation rules from ProductBase
class ProductCreate(ProductBase):
    #pass #Same fields as ProductBase for now
    category_id: int
    supplier_id: int

#Use for outgoing response when returning a product while inheriting all validation rules from ProductBase
class ProductResponse(ProductBase):
    id: int
    category: CategoryResponse
    supplier: SupplierResponse
    

    class Config:
        from_attributes = True #Lets Pydantic read SQLAlchemymodels

#-----------------------NESTED RELATIONSHIP---------------------------------------------
class SupplierWithProducts(SupplierResponse):
    products: List[ProductResponse]

class CategoryWithProducts(CategoryResponse):
    products: List[ProductResponse]
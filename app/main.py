from fastapi import FastAPI
from .database import Base, engine
from .routes import products, categories, suppliers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory API")

app.include_router(products.router)
app.include_router(categories.router)
app.include_router(suppliers.router)
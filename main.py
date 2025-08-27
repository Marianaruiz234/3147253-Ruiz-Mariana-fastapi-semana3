from fastapi import FastAPI
from routers import products

app = FastAPI(title="API Inventario Simple - Semana 3")

app.include_router(products.router)

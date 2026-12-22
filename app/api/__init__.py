from fastapi import APIRouter
from .health import healthRouter
from .product_catalog import productCatalogRouter

def register_routers(app):
    router = APIRouter()
    router.include_router(healthRouter, tags=["health"])
    router.include_router(productCatalogRouter, tags=["product_catalog"])
    
    app.include_router(router)


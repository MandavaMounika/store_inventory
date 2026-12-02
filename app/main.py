from fastapi import FastAPI

from app.core.logging_config import setup_logging
from app.routes.product import router as product_router

setup_logging()

app = FastAPI(
    title="Store Inventory API",
    description="API for managing store products and inventory",
    version="1.0.0"
)

app.include_router(product_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Store Inventory API"
    }
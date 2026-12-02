import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.schema.product_schema import ProductCreate, ProductResponse

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):

    logger.info("Creating a new product: %s", product.name)

    try:
        new_product = Product(
            name=product.name,
            description=product.description,
            price=product.price,
            quantity=product.quantity,
            category=product.category
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        logger.info("Product created successfully with ID: %s", new_product.id)

        return new_product

    except Exception:
        db.rollback()
        logger.exception("Error while creating product")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Something went wrong while creating the product"
        )


@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    logger.info("Fetching all products")

    products = db.query(Product).all()

    return products


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):

    logger.info("Fetching product with ID: %s", product_id)

    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        logger.warning("Product with ID %s not found", product_id)

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductCreate,
    db: Session = Depends(get_db)
):
    logger.info("Updating product with ID: %s", product_id)

    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        logger.warning("Product with ID %s not found", product_id)
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    try:
        product.name = product_data.name
        product.description = product_data.description
        product.price = product_data.price
        product.quantity = product_data.quantity
        product.category = product_data.category

        db.commit()
        db.refresh(product)

        logger.info("Product updated successfully")

        return product

    except Exception:
        db.rollback()
        logger.exception("Error updating product")
        raise HTTPException(
            status_code=500,
            detail="Error updating product"
        )
@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    logger.info("Deleting product with ID: %s", product_id)

    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        logger.warning("Product with ID %s not found", product_id)
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    try:
        db.delete(product)
        db.commit()

        logger.info("Product deleted successfully")

        return {
            "message": "Product deleted successfully",
            "product_id": product_id
        }

    except Exception:
        db.rollback()
        logger.exception("Error deleting product")
        raise HTTPException(
            status_code=500,
            detail="Error deleting product"
        )
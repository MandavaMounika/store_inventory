from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict
class ProductCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        description="Name of the product"
    )
    description: str | None = Field(
        default=None,
        description="Description of the product"
    )
    price: Decimal = Field(
        ...,
        gt=0,
        description="Price of the product"
    )
    quantity: int = Field(
        ...,
        ge=0,
        description="Quantity of the product in stock"
    )
    category: str = Field(
        ...,
        min_length=1,
        description="Product category"
    )
class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    description: str | None
    price: Decimal
    quantity: int
    category: str

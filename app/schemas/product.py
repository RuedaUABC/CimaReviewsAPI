from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):
    name: str = Field(..., description="Nombre del producto")
    price: float = Field(..., description="Precio del producto")
    description: Optional[str] = Field(None, description="Descripción opcional del producto")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Taco al pastor",
                "price": 2.5,
                "description": "Con piña y cilantro"
            }
        }
    )


class ProductResponse(ProductCreate):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Taco al pastor",
                "price": 2.5,
                "description": "Con piña y cilantro"
            }
        }
    )

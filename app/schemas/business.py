from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict
from .product import ProductResponse, ProductCreate
from .review import ReviewResponse


class Category(str, Enum):
    VEGANO = "VEGANO"
    CAFETERIA = "CAFETERIA"
    ASIATICA = "ASIATICA"
    RAMEN = "RAMEN"
    MEXICANA = "MEXICANA"
    DESAYUNOS = "DESAYUNOS"
    PANADERIA = "PANADERIA"
    SUSHI = "SUSHI"
    PIZZA = "PIZZA"
    HAMBURGUESAS = "HAMBURGUESAS"
    TACOS = "TACOS"
    ITALIANA = "ITALIANA"
    ENSALADAS = "ENSALADAS"
    POSTRES = "POSTRES"


class Location(BaseModel):
    lat: float = Field(..., description="Latitud geográfica")
    lng: float = Field(..., description="Longitud geográfica")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "lat": 19.4326,
                "lng": -99.1332
            }
        }
    )


class BusinessBase(BaseModel):
    name: str = Field(..., description="Nombre del negocio")
    owner_id: str = Field(..., description="ID del propietario del negocio")
    location: Location = Field(..., description="Ubicación geográfica del negocio")
    categories: List[Category] = Field(..., description="Categorías del negocio")
    description: Optional[str] = Field(None, description="Descripción del negocio")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Taquería El Buen Sazón",
                "owner_id": "user_456",
                "location": {"lat": 19.4326, "lng": -99.1332},
                "categories": ["TACOS", "MEXICANA"],
                "description": "La mejor taquería de la ciudad"
            }
        }
    )


class BusinessCreate(BusinessBase):
    products: Optional[List[ProductCreate]] = Field(None, description="Lista de productos iniciales")


class BusinessUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Nombre del negocio")
    location: Optional[Location] = Field(None, description="Ubicación geográfica")
    categories: Optional[List[Category]] = Field(None, description="Categorías del negocio")
    description: Optional[str] = Field(None, description="Descripción del negocio")
    products: Optional[List[ProductCreate]] = Field(None, description="Productos del negocio")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Taquería El Buen Sazón Actualizada",
                "location": {"lat": 19.4326, "lng": -99.1332},
                "categories": ["TACOS", "MEXICANA"],
                "description": "Descripción actualizada"
            }
        }
    )


class BusinessListResponse(BaseModel):
    id: str = Field(..., description="ID único del negocio")
    name: str = Field(..., description="Nombre del negocio")
    owner_id: str = Field(..., description="ID del propietario")
    location: Location = Field(..., description="Ubicación geográfica del negocio")
    avg_rating: float = Field(..., description="Calificación promedio del negocio")
    categories: List[Category] = Field(..., description="Categorías del negocio")
    description: Optional[str] = Field(None, description="Descripción del negocio")
    distance_km: Optional[float] = Field(None, description="Distancia en kilómetros desde la ubicación de búsqueda")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "biz_123",
                "name": "Taquería El Buen Sazón",
                "owner_id": "user_456",
                "location": {"lat": 19.4326, "lng": -99.1332},
                "avg_rating": 4.8,
                "categories": ["TACOS", "MEXICANA"],
                "description": "La mejor taquería de la ciudad",
                "distance_km": 1.2
            }
        }
    )


class BusinessDetailResponse(BusinessListResponse):
    products: List[ProductResponse] = Field(..., description="Productos ofrecidos por el negocio")
    reviews: List[ReviewResponse] = Field(..., description="Reseñas del negocio")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "biz_123",
                "name": "Taquería El Buen Sazón",
                "owner_id": "user_456",
                "location": {"lat": 19.4326, "lng": -99.1332},
                "avg_rating": 4.8,
                "categories": ["TACOS", "MEXICANA"],
                "products": [
                    {"name": "Taco al pastor", "price": 2.5, "description": None}
                ],
                "reviews": [
                    {
                        "id": "rev_789",
                        "business_id": "biz_123",
                        "user_id": "user_101",
                        "rating": 5.0,
                        "comment": "Excelente sabor",
                        "images": ["https://cdn.cimareviews.com/img1.jpg"],
                        "created_at": "2025-01-20T18:45:00Z",
                        "user": {
                            "id": "user_101",
                            "name": "María Pérez",
                            "email": "maria@example.com",
                            "roles": ["CUSTOMER"],
                            "created_at": "2025-01-10T09:00:00Z"
                        }
                    }
                ]
            }
        }
    )

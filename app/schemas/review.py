from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict
from .user import UserResponse


class ReviewBase(BaseModel):
    business_id: str = Field(..., description="ID del negocio reseñado")
    user_id: str = Field(..., description="ID del usuario que publica la reseña")
    rating: float = Field(..., description="Calificación numérica del negocio")
    comment: str = Field(..., description="Comentario de la reseña")
    images: Optional[List[str]] = Field(default=None, description="URLs opcionales de imágenes")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "business_id": "biz_123",
                "user_id": "user_101",
                "rating": 5.0,
                "comment": "Excelente sabor",
                "images": ["https://cdn.cimareviews.com/img1.jpg"]
            }
        }
    )


class ReviewCreate(BaseModel):
    business_id: str = Field(..., description="ID del negocio reseñado")
    rating: float = Field(..., description="Calificación numérica del negocio")
    comment: str = Field(..., description="Comentario de la reseña")
    images: Optional[List[str]] = Field(default=None, description="URLs opcionales de imágenes")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "business_id": "biz_123",
                "rating": 5.0,
                "comment": "¡Delicioso! Excelente servicio",
                "images": ["https://imgur.com/foto1.jpg"]
            }
        }
    )


class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, description="Calificación numérica del negocio")
    comment: Optional[str] = Field(None, description="Comentario de la reseña")
    images: Optional[List[str]] = Field(None, description="URLs opcionales de imágenes")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "rating": 4.5,
                "comment": "Muy buena atención",
                "images": ["https://imgur.com/foto1.jpg"]
            }
        }
    )


class ReviewResponse(ReviewBase):
    id: str = Field(..., description="ID único de la reseña")
    created_at: datetime = Field(..., description="Fecha de creación de la reseña en formato ISO 8601")
    user: Optional[UserResponse] = Field(None, description="Información opcional del usuario autor")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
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
        }
    )

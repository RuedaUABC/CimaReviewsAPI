from enum import Enum
from typing import Generic, List, Optional, TypeVar
from pydantic import BaseModel, Field, ConfigDict
from pydantic.generics import GenericModel

T = TypeVar("T")

class MessageResponse(BaseModel):
    message: str = Field(..., description="Mensaje informativo")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message": "Operación completada con éxito"
            }
        }
    )


class ErrorResponse(BaseModel):
    detail: str = Field(..., description="Descripción del error")
    code: Optional[str] = Field(None, description="Código interno de error")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "detail": "Recurso no encontrado",
                "code": "NOT_FOUND"
            }
        }
    )


class PaginatedResponse(GenericModel, Generic[T]):
    data: List[T] = Field(..., description="Lista de elementos paginados")
    total: int = Field(..., description="Total de elementos disponibles")
    page: int = Field(..., description="Página actual")
    limit: int = Field(..., description="Cantidad de elementos por página")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "data": [],
                "total": 100,
                "page": 1,
                "limit": 20
            }
        }
    )

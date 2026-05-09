from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class ReportStatus(str, Enum):
    PENDING = "PENDING"
    REVIEWED = "REVIEWED"
    RESOLVED = "RESOLVED"
    REJECTED = "REJECTED"


class ReportBase(BaseModel):
    reason: str = Field(..., description="Motivo del reporte")
    reporter_id: str = Field(..., description="ID del usuario que realiza el reporte")
    reported_user_id: str = Field(..., description="ID del usuario reportado")
    business_id: Optional[str] = Field(None, description="ID del negocio asociado, si aplica")
    review_id: Optional[str] = Field(None, description="ID de la reseña asociada, si aplica")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "reason": "Lenguaje ofensivo",
                "reporter_id": "user_456",
                "reported_user_id": "user_789",
                "business_id": None,
                "review_id": "rev_789"
            }
        }
    )


class ReportCreate(ReportBase):
    pass


class ReportUpdate(BaseModel):
    reason: Optional[str] = Field(None, description="Motivo del reporte")
    status: Optional[ReportStatus] = Field(None, description="Estado actual del reporte")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "reason": "Lenguaje ofensivo",
                "status": "REVIEWED"
            }
        }
    )


class ReportResponse(ReportBase):
    id: str = Field(..., description="ID único del reporte")
    status: ReportStatus = Field(..., description="Estado del reporte")
    created_at: datetime = Field(..., description="Fecha de creación en formato ISO 8601")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "rep_001",
                "reason": "Lenguaje ofensivo",
                "reporter_id": "user_456",
                "reported_user_id": "user_789",
                "business_id": None,
                "review_id": "rev_789",
                "status": "PENDING",
                "created_at": "2025-01-21T09:00:00Z"
            }
        }
    )

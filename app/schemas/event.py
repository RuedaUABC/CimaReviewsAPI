from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict


class EventBase(BaseModel):
    title: str = Field(..., description="Título del evento")
    description: str = Field(..., description="Descripción del evento")
    date: datetime = Field(..., description="Fecha y hora del evento en formato ISO 8601")
    business_ids: List[str] = Field(..., description="IDs de los negocios participantes")
    image_url: str = Field(..., description="URL de la imagen del evento")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Noche de Tacos",
                "description": "Descuentos en todos los tacos",
                "date": "2025-02-14T20:00:00Z",
                "business_ids": ["biz_123", "biz_456"],
                "image_url": "https://cdn.cimareviews.com/event.jpg"
            }
        }
    )


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    title: Optional[str] = Field(None, description="Título del evento")
    description: Optional[str] = Field(None, description="Descripción del evento")
    date: Optional[datetime] = Field(None, description="Fecha y hora del evento")
    business_ids: Optional[List[str]] = Field(None, description="IDs de los negocios participantes")
    image_url: Optional[str] = Field(None, description="URL de la imagen del evento")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Noche de Sopes",
                "description": "Oferta en sopes y aguas frescas",
                "date": "2025-03-08T19:00:00Z",
                "business_ids": ["biz_789"],
                "image_url": "https://cdn.cimareviews.com/event2.jpg"
            }
        }
    )


class EventResponse(EventBase):
    id: str = Field(..., description="ID único del evento")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "evt_001",
                "title": "Noche de Tacos",
                "description": "Descuentos en todos los tacos",
                "date": "2025-02-14T20:00:00Z",
                "business_ids": ["biz_123", "biz_456"],
                "image_url": "https://cdn.cimareviews.com/event.jpg"
            }
        }
    )

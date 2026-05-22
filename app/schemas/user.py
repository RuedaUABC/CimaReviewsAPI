from enum import Enum
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from app.core.security import validate_bcrypt_password_length


class Role(str, Enum):
    ADMIN = "ADMIN"
    MODERATOR = "MODERATOR"
    SELLER = "SELLER"
    CUSTOMER = "CUSTOMER"


class UserBase(BaseModel):
    name: Optional[str] = Field(None, description="Nombre completo del usuario")
    email: Optional[EmailStr] = Field(None, description="Correo electrónico del usuario")
    roles: Optional[List[Role]] = Field(None, description="Roles asignados al usuario")


class UserCreate(UserBase):
    name: str = Field(..., description="Nombre completo del usuario")
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    password: str = Field(..., description="Contraseña segura")
    roles: List[Role] = Field(default=[Role.CUSTOMER], description="Roles iniciales del usuario")

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, value: str) -> str:
        return validate_bcrypt_password_length(value)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Ana García",
                "email": "ana@example.com",
                "password": "SecurePass123",
                "roles": ["CUSTOMER"]
            }
        }
    )


class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Nombre completo del usuario")
    email: Optional[EmailStr] = Field(None, description="Correo electrónico del usuario")
    roles: Optional[List[Role]] = Field(None, description="Roles del usuario")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Ana G. López",
                "email": "ana.lopez@example.com",
                "roles": ["CUSTOMER"]
            }
        }
    )


class UserResponse(BaseModel):
    id: str = Field(..., description="ID único del usuario")
    name: str = Field(..., description="Nombre completo del usuario")
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    roles: List[Role] = Field(default=[Role.CUSTOMER], description="Roles del usuario")
    created_at: datetime = Field(..., description="Fecha de creación en formato ISO 8601")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "name": "Ana García",
                "email": "ana@example.com",
                "roles": ["CUSTOMER"],
                "created_at": "2025-01-15T10:30:00Z"
            }
        }
    )

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from app.core.security import validate_bcrypt_password_length
from .user import UserResponse


class LoginRequest(BaseModel):
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    password: str = Field(..., description="Contraseña del usuario")

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, value: str) -> str:
        return validate_bcrypt_password_length(value)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "ana@example.com",
                "password": "SecurePass123"
            }
        }
    )


class RegisterRequest(BaseModel):
    name: str = Field(..., description="Nombre completo del usuario")
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    password: str = Field(..., description="Contraseña segura")

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, value: str) -> str:
        return validate_bcrypt_password_length(value)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Ana García",
                "email": "ana@example.com",
                "password": "SecurePass123"
            }
        }
    )


class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., description="Token de refresco JWT")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "refresh_token": "eyJhbGciOiJIUzI1NiIs..."
            }
        }
    )


class LoginResponse(BaseModel):
    token: str = Field(..., description="Token de acceso JWT")
    user: UserResponse = Field(..., description="Datos del usuario autenticado")
    expires_at: datetime = Field(..., description="Fecha de expiración del token en formato ISO 8601")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "token": "eyJhbGciOiJIUzI1NiIs...",
                "user": {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Ana García",
                    "email": "ana@example.com",
                    "roles": ["CUSTOMER"],
                    "created_at": "2025-01-15T10:30:00Z"
                },
                "expires_at": "2025-01-15T11:00:00Z"
            }
        }
    )

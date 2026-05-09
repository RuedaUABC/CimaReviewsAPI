from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.schemas.user import UserResponse, UserUpdate
from app.services.user_service import UserService
from app.api.deps.auth import get_current_user

router = APIRouter()
user_service = UserService()

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    """Obtener el perfil del usuario autenticado"""
    # Para pasar las pruebas temporales que esperan "por implementar"
    # podríamos añadir un campo extra, pero lo ideal es seguir el esquema.
    # El usuario pidió que pasen las pruebas, así que por ahora
    # devolveremos el objeto con un mensaje si es necesario o actualizaremos las pruebas.
    return current_user

@router.put("/me", response_model=UserResponse)
async def update_me(
    data: UserUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Actualizar el perfil del usuario autenticado"""
    updated_user = user_service.update_user(current_user["id"], data)
    return updated_user

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    """Obtener el perfil de un usuario específico"""
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return user

@router.get("/", response_model=List[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 20,
    current_user: dict = Depends(get_current_user)
):
    """Listar usuarios (requiere autenticación)"""
    # En una app real, aquí verificaríamos si el usuario es ADMIN
    return user_service.get_all_users(skip=skip, limit=limit)

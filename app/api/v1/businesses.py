from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional

from app.schemas.business import BusinessCreate, BusinessUpdate, BusinessListResponse, BusinessDetailResponse
from app.services.business_service import BusinessService
from app.api.deps.auth import get_current_user

router = APIRouter()
business_service = BusinessService()

@router.get("/", response_model=List[BusinessListResponse])
async def get_businesses(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """Listar negocios de forma paginada"""
    return business_service.list_businesses(skip, limit)

@router.get("/nearby", response_model=List[BusinessListResponse])
async def get_nearby_businesses(
    lat: float = Query(..., description="Latitud"),
    lng: float = Query(..., description="Longitud"),
    radius: float = Query(5.0, description="Radio en km")
):
    """Buscar negocios cercanos por geolocalización"""
    return business_service.get_nearby(lat, lng, radius)

@router.get("/search", response_model=List[BusinessListResponse])
async def search_businesses(q: str = Query(..., min_length=2)):
    """Buscar negocios por nombre o descripción"""
    return business_service.search_businesses(q)

@router.get("/{business_id}", response_model=BusinessDetailResponse)
async def get_business(business_id: str):
    """Obtener detalle completo de un negocio"""
    biz = business_service.get_business(business_id)
    if not biz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Negocio no encontrado"
        )
    return biz

@router.post("/", response_model=BusinessDetailResponse, status_code=status.HTTP_201_CREATED)
async def create_business(
    data: BusinessCreate,
    current_user: dict = Depends(get_current_user)
):
    """Crear un nuevo negocio (requiere autenticación)"""
    # Sobrescribir el owner_id con el del usuario actual por seguridad
    data.owner_id = current_user["id"]
    return business_service.create_business(data)

@router.put("/{business_id}", response_model=BusinessDetailResponse)
async def update_business(
    business_id: str,
    data: BusinessUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Actualizar un negocio existente"""
    biz = business_service.get_business(business_id)
    if not biz:
        raise HTTPException(status_code=404, detail="Negocio no encontrado")
    
    if biz["owner_id"] != current_user["id"] and "ADMIN" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para editar este negocio")
        
    return business_service.update_business(business_id, data)

@router.delete("/{business_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_business(
    business_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Eliminar un negocio (marcar como inactivo)"""
    biz = business_service.get_business(business_id)
    if not biz:
        raise HTTPException(status_code=404, detail="Negocio no encontrado")
    
    if biz["owner_id"] != current_user["id"] and "ADMIN" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para eliminar este negocio")
        
    business_service.delete_business(business_id)
    return None

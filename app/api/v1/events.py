from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional

from app.schemas.event import EventCreate, EventUpdate, EventResponse
from app.services.event_service import EventService
from app.api.deps.auth import get_current_user

router = APIRouter()
event_service = EventService()

@router.get("/", response_model=List[EventResponse])
async def get_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """Listar eventos próximos"""
    return event_service.list_events(skip, limit)

@router.get("/{event_id}", response_model=EventResponse)
async def get_event(event_id: str):
    """Obtener detalle de un evento"""
    event = event_service.get_event(event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return event

@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    data: EventCreate,
    current_user: dict = Depends(get_current_user)
):
    """Crear un nuevo evento (requiere ser ADMIN o MODERATOR)"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para crear eventos")
    return event_service.create_event(data)

@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: str,
    data: EventUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Actualizar un evento"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para editar eventos")
    event = event_service.update_event(event_id, data)
    if not event:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return event

@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Eliminar un evento"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para eliminar eventos")
    if not event_service.delete_event(event_id):
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return None

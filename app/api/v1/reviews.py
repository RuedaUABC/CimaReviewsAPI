from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional

from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from app.services.review_service import ReviewService
from app.api.deps.auth import get_current_user

router = APIRouter()
review_service = ReviewService()

@router.get("/", response_model=List[ReviewResponse])
async def get_reviews(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """Listar todas las reseñas (paginado)"""
    return review_service.list_reviews(skip, limit)

@router.get("/business/{business_id}", response_model=List[ReviewResponse])
async def get_business_reviews(
    business_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """Obtener reseñas de un negocio específico"""
    return review_service.get_business_reviews(business_id, skip, limit)

@router.get("/{review_id}", response_model=ReviewResponse)
async def get_review(review_id: str):
    """Obtener detalle de una reseña"""
    review = review_service.get_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    return review

@router.post("/", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED)
async def create_review(
    data: ReviewCreate,
    current_user: dict = Depends(get_current_user)
):
    """Publicar una nueva reseña (requiere autenticación)"""
    return review_service.create_review(current_user["id"], data)

@router.put("/{review_id}", response_model=ReviewResponse)
async def update_review(
    review_id: str,
    data: ReviewUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Actualizar una reseña existente"""
    review = review_service.get_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    
    if review["user_id"] != current_user["id"] and "ADMIN" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para editar esta reseña")
        
    return review_service.update_review(review_id, data)

@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_review(
    review_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Eliminar una reseña (borrado lógico)"""
    review = review_service.get_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    
    if review["user_id"] != current_user["id"] and "ADMIN" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para eliminar esta reseña")
        
    review_service.delete_review(review_id)
    return None

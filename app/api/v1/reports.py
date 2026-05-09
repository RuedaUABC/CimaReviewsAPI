from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional

from app.schemas.report import ReportCreate, ReportUpdate, ReportResponse
from app.services.report_service import ReportService
from app.api.deps.auth import get_current_user

router = APIRouter()
report_service = ReportService()

@router.get("/", response_model=List[ReportResponse])
async def get_reports(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: dict = Depends(get_current_user)
):
    """Listar todos los reportes (solo ADMIN o MODERATOR)"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para ver los reportes")
    return report_service.list_reports(skip, limit)

@router.get("/{report_id}", response_model=ReportResponse)
async def get_report(
    report_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Obtener detalle de un reporte"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para ver este reporte")
    
    report = report_service.get_report(report_id)
    if not report:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return report

@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
async def create_report(
    data: ReportCreate,
    current_user: dict = Depends(get_current_user)
):
    """Crear un nuevo reporte (requiere autenticación)"""
    # Forzar el reporter_id al usuario actual
    data.reporter_id = current_user["id"]
    return report_service.create_report(data)

@router.put("/{report_id}", response_model=ReportResponse)
async def update_report(
    report_id: str,
    data: ReportUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Actualizar estado de un reporte (solo ADMIN o MODERATOR)"""
    if "ADMIN" not in current_user["roles"] and "MODERATOR" not in current_user["roles"]:
        raise HTTPException(status_code=403, detail="No tienes permiso para actualizar reportes")
    report = report_service.update_report(report_id, data)
    if not report:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return report

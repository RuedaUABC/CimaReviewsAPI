from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def create_report():
    return {"message": "Create report - por implementar"}

@router.get("/")
async def get_reports():
    return {"message": "Get reports - por implementar"}

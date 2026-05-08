from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_businesses():
    return {"message": "Get businesses - por implementar"}

@router.get("/nearby")
async def get_nearby_businesses():
    return {"message": "Get nearby businesses - por implementar"}

@router.get("/{business_id}")
async def get_business(business_id: str):
    return {"message": f"Get business {business_id} - por implementar"}

@router.post("/")
async def create_business():
    return {"message": "Create business - por implementar"}

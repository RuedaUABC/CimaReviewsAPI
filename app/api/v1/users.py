from fastapi import APIRouter

router = APIRouter()

@router.get("/me")
async def get_me():
    return {"message": "Get current user - por implementar"}

@router.put("/me")
async def update_me():
    return {"message": "Update current user - por implementar"}

@router.get("/{user_id}")
async def get_user(user_id: str):
    return {"message": f"Get user {user_id} - por implementar"}

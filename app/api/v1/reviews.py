from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def create_review():
    return {"message": "Create review - por implementar"}

@router.delete("/{review_id}")
async def delete_review(review_id: str):
    return {"message": f"Delete review {review_id} - por implementar"}

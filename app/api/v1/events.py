from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_events():
    return {"message": "Get events - por implementar"}

@router.get("/{event_id}")
async def get_event(event_id: str):
    return {"message": f"Get event {event_id} - por implementar"}

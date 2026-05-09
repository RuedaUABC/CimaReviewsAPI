from typing import List, Optional, Dict, Any
from app.repositories.event_repository import EventRepository
from app.schemas.event import EventCreate, EventUpdate

class EventService:
    def __init__(self):
        self.repository = EventRepository()

    def list_events(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_all(skip, limit)

    def get_event(self, event_id: str) -> Optional[Dict[str, Any]]:
        return self.repository.get_by_id(event_id)

    def create_event(self, data: EventCreate) -> Dict[str, Any]:
        return self.repository.create(data.model_dump())

    def update_event(self, event_id: str, data: EventUpdate) -> Optional[Dict[str, Any]]:
        return self.repository.update(event_id, data.model_dump(exclude_unset=True))

    def delete_event(self, event_id: str) -> bool:
        return self.repository.delete(event_id)

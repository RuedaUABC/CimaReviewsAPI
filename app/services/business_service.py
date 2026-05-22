from typing import List, Optional, Dict, Any
from app.repositories.business_repository import BusinessRepository
from app.schemas.business import BusinessCreate, BusinessUpdate

class BusinessService:
    def __init__(self):
        self.repository = BusinessRepository()

    def list_businesses(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_all(skip, limit)

    def list_businesses_by_user(self, user_id: str, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_by_owner_id(user_id, skip, limit)

    def get_nearby(self, lat: float, lng: float, radius_km: float = 5) -> List[Dict[str, Any]]:
        return self.repository.find_nearby(lat, lng, radius_km)

    def search_businesses(self, query: str) -> List[Dict[str, Any]]:
        return self.repository.search(query)

    def get_business(self, business_id: str) -> Optional[Dict[str, Any]]:
        return self.repository.get_by_id(business_id)

    def create_business(self, business_data: BusinessCreate) -> Dict[str, Any]:
        return self.repository.create(business_data.model_dump())

    def update_business(self, business_id: str, business_data: BusinessUpdate) -> Optional[Dict[str, Any]]:
        return self.repository.update(business_id, business_data.model_dump(exclude_unset=True))

    def delete_business(self, business_id: str) -> bool:
        return self.repository.delete(business_id)

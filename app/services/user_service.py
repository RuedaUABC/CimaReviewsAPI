from typing import List, Optional, Dict, Any
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserUpdate

class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def get_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        return self.repository.get_by_id(user_id)

    def update_user(self, user_id: str, user_data: UserUpdate) -> Optional[Dict[str, Any]]:
        update_dict = user_data.model_dump(exclude_unset=True)
        return self.repository.update(user_id, update_dict)

    def get_all_users(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.list_users(skip, limit)

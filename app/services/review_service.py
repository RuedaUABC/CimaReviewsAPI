from typing import List, Optional, Dict, Any
from app.repositories.review_repository import ReviewRepository
from app.schemas.review import ReviewCreate, ReviewUpdate

class ReviewService:
    def __init__(self):
        self.repository = ReviewRepository()

    def list_reviews(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_all(skip, limit)

    def get_business_reviews(self, business_id: str, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_by_business(business_id, skip, limit)

    def get_review(self, review_id: str) -> Optional[Dict[str, Any]]:
        return self.repository.get_by_id(review_id)

    def create_review(self, user_id: str, data: ReviewCreate) -> Dict[str, Any]:
        review_data = data.model_dump()
        review_data["user_id"] = user_id
        return self.repository.create(review_data)

    def update_review(self, review_id: str, data: ReviewUpdate) -> Optional[Dict[str, Any]]:
        return self.repository.update(review_id, data.model_dump(exclude_unset=True))

    def delete_review(self, review_id: str) -> bool:
        return self.repository.delete(review_id)

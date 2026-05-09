from typing import List, Optional, Dict, Any
from database.db_sqlite import get_db_cursor
import uuid

class ReviewRepository:
    def get_all(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT * FROM reviews_with_users
                ORDER BY created_at DESC
                LIMIT ? OFFSET ?
            """, (limit, skip))
            reviews = [self._map_review(row) for row in cur.fetchall()]
            return reviews

    def get_by_id(self, review_id: str) -> Optional[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("SELECT * FROM reviews_with_users WHERE id = ?", (review_id,))
            row = cur.fetchone()
            if not row:
                return None
            return self._map_review(row)

    def get_by_business(self, business_id: str, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT * FROM reviews_with_users
                WHERE business_id = ?
                ORDER BY created_at DESC
                LIMIT ? OFFSET ?
            """, (business_id, limit, skip))
            return [self._map_review(row) for row in cur.fetchall()]

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        review_id = str(uuid.uuid4().hex[:32])
        
        with get_db_cursor() as cur:
            cur.execute("""
                INSERT INTO reviews (id, business_id, user_id, rating, comment)
                VALUES (?, ?, ?, ?, ?)
            """, (
                review_id, data["business_id"], data["user_id"],
                data["rating"], data["comment"]
            ))
            
            # Images
            if data.get("images"):
                for img_url in data["images"]:
                    cur.execute("""
                        INSERT INTO review_images (review_id, image_url)
                        VALUES (?, ?)
                    """, (review_id, img_url))
                    
        return self.get_by_id(review_id)

    def update(self, review_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        fields = []
        params = []
        if "rating" in data:
            fields.append("rating = ?")
            params.append(data["rating"])
        if "comment" in data:
            fields.append("comment = ?")
            params.append(data["comment"])
        if "images" in data:
            with get_db_cursor() as cur:
                cur.execute("DELETE FROM review_images WHERE review_id = ?", (review_id,))
                for img_url in data["images"]:
                    cur.execute("INSERT INTO review_images (review_id, image_url) VALUES (?, ?)", (review_id, img_url))
            
        if fields:
            params.append(review_id)
            with get_db_cursor() as cur:
                cur.execute(f"UPDATE reviews SET {', '.join(fields)} WHERE id = ?", params)
        return self.get_by_id(review_id)

    def delete(self, review_id: str) -> bool:
        with get_db_cursor() as cur:
            # We do a soft delete
            cur.execute("UPDATE reviews SET is_deleted = 1 WHERE id = ?", (review_id,))
            return True

    def _map_review(self, row) -> Dict[str, Any]:
        r = dict(row)
        # Fetch images from separate table
        with get_db_cursor() as cur:
            cur.execute("SELECT image_url FROM review_images WHERE review_id = ?", (r["id"],))
            r["images"] = [row[0] for row in cur.fetchall()]
        
        # Nest user object for ReviewResponse
        r["user"] = {
            "id": r["user_id"],
            "name": r.get("user_name", "Usuario"),
            "email": "user@example.com", # Placeholder
            "roles": ["CUSTOMER"],
            "created_at": r["created_at"]
        }
        return r

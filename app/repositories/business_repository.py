from typing import List, Optional, Dict, Any
from database.db_sqlite import get_db_cursor, distance_haversine
import uuid

class BusinessRepository:
    def _add_location_and_categories(self, cur, businesses: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        for biz in businesses:
            biz["location"] = {"lat": biz.get("latitude", 0), "lng": biz.get("longitude", 0)}
            cur.execute("SELECT category_name FROM business_categories WHERE business_id = ?", (biz["id"],))
            biz["categories"] = [row[0] for row in cur.fetchall()]
        return businesses

    def get_all(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, name, slug, owner_id, latitude, longitude, address, phone, email, description, avg_rating, review_count
                FROM businesses
                WHERE is_active = 1
                LIMIT ? OFFSET ?
            """, (limit, skip))
            businesses = [dict(row) for row in cur.fetchall()]
            return self._add_location_and_categories(cur, businesses)

    def get_by_owner_id(self, owner_id: str, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, name, slug, owner_id, latitude, longitude, address, phone, email, description, avg_rating, review_count
                FROM businesses
                WHERE is_active = 1 AND owner_id = ?
                ORDER BY created_at DESC
                LIMIT ? OFFSET ?
            """, (owner_id, limit, skip))
            businesses = [dict(row) for row in cur.fetchall()]
            return self._add_location_and_categories(cur, businesses)

    def get_by_id(self, business_id: str) -> Optional[Dict[str, Any]]:
        from database.db_sqlite import get_business_detail
        biz = get_business_detail(business_id)
        if biz:
            biz["location"] = {"lat": biz.get("latitude", 0), "lng": biz.get("longitude", 0)}
            # Map flat reviews to nested user objects for ReviewResponse
            reviews = []
            for r in biz.get("reviews", []):
                review_dict = dict(r)
                review_dict["user"] = {
                    "id": r["user_id"],
                    "name": r.get("user_name", "Usuario"),
                    "email": "user@example.com", # Email is not in reviews view, using placeholder or could fetch
                    "roles": ["CUSTOMER"],
                    "created_at": r["created_at"]
                }
                # Images are usually a JSON string or separate table, db_sqlite handles it?
                # Actually db_sqlite.py doesn't seem to fetch images for reviews in get_business_detail
                review_dict["images"] = [] 
                reviews.append(review_dict)
            biz["reviews"] = reviews
            
            # Map products
            products = []
            for p in biz.get("products", []):
                products.append(dict(p))
            biz["products"] = products
            
        return biz

    def find_nearby(self, lat: float, lng: float, radius_km: float = 5) -> List[Dict[str, Any]]:
        from database.db_sqlite import find_nearby_businesses
        businesses = find_nearby_businesses(lat, lng, radius_km)
        for biz in businesses:
            biz["location"] = {"lat": biz.get("latitude", 0), "lng": biz.get("longitude", 0)}
            with get_db_cursor() as cur:
                cur.execute("SELECT category_name FROM business_categories WHERE business_id = ?", (biz["id"],))
                biz["categories"] = [row[0] for row in cur.fetchall()]
        return businesses

    def search(self, query: str) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, name, slug, owner_id, latitude, longitude, address, avg_rating, description
                FROM businesses
                WHERE is_active = 1 AND (name LIKE ? OR description LIKE ?)
            """, (f"%{query}%", f"%{query}%"))
            businesses = [dict(row) for row in cur.fetchall()]
            return self._add_location_and_categories(cur, businesses)

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        biz_id = str(uuid.uuid4().hex[:32])
        location = data.get("location", {"lat": 0, "lng": 0})
        
        # Generate slug if not present
        name = data["name"]
        slug = name.lower().replace(" ", "-") # Simple slug logic
        
        with get_db_cursor() as cur:
            cur.execute("""
                INSERT INTO businesses (id, name, slug, owner_id, latitude, longitude, address, phone, email, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                biz_id, name, slug, data["owner_id"], 
                location["lat"], location["lng"],
                data.get("address", ""), data.get("phone", ""),
                data.get("email", ""), data.get("description", "")
            ))
            
            # Categories
            categories = data.get("categories") or []
            for cat in categories:
                cur.execute("INSERT INTO business_categories (business_id, category_name) VALUES (?, ?)", (biz_id, str(cat.value if hasattr(cat, 'value') else cat)))
            
            # Products
            products = data.get("products") or []
            for prod in products:
                prod_id = str(uuid.uuid4().hex[:32])
                cur.execute("""
                    INSERT INTO products (id, business_id, name, description, price)
                    VALUES (?, ?, ?, ?, ?)
                """, (prod_id, biz_id, prod["name"], prod.get("description", ""), prod["price"]))
                
        return self.get_by_id(biz_id)

    def update(self, business_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        # This is a bit complex for raw SQL but doable
        fields = []
        params = []
        if "name" in data:
            fields.append("name = ?")
            params.append(data["name"])
        if "location" in data:
            fields.append("latitude = ?")
            params.append(data["location"]["lat"])
            fields.append("longitude = ?")
            params.append(data["location"]["lng"])
        if "description" in data:
            fields.append("description = ?")
            params.append(data["description"])
            
        if fields:
            params.append(business_id)
            with get_db_cursor() as cur:
                cur.execute(f"UPDATE businesses SET {', '.join(fields)} WHERE id = ?", params)
        
        if "categories" in data:
            with get_db_cursor() as cur:
                cur.execute("DELETE FROM business_categories WHERE business_id = ?", (business_id,))
                for cat in data["categories"]:
                    cur.execute("INSERT INTO business_categories (business_id, category_name) VALUES (?, ?)", (business_id, cat))
                    
        return self.get_by_id(business_id)

    def delete(self, business_id: str) -> bool:
        with get_db_cursor() as cur:
            cur.execute("UPDATE businesses SET is_active = 0 WHERE id = ?", (business_id,))
            return True

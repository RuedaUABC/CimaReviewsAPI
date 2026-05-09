from typing import List, Optional, Dict, Any
from database.db_sqlite import get_db_cursor
import uuid
from datetime import datetime, timedelta

class EventRepository:
    def get_all(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, title, slug, description, start_date as date, image_url
                FROM events
                WHERE is_active = 1
                ORDER BY start_date ASC
                LIMIT ? OFFSET ?
            """, (limit, skip))
            events = [dict(row) for row in cur.fetchall()]
            for evt in events:
                evt["business_ids"] = self._get_event_businesses(evt["id"])
            return events

    def get_by_id(self, event_id: str) -> Optional[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, title, slug, description, start_date as date, image_url
                FROM events
                WHERE id = ? AND is_active = 1
            """, (event_id,))
            row = cur.fetchone()
            if not row:
                return None
            evt = dict(row)
            evt["business_ids"] = self._get_event_businesses(evt["id"])
            return evt

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        evt_id = str(uuid.uuid4().hex[:32])
        title = data["title"]
        slug = title.lower().replace(" ", "-")
        date_str = data["date"].isoformat() if isinstance(data["date"], datetime) else data["date"]
        # Set end_date as start_date + 4 hours by default if not provided
        end_date = (data["date"] + timedelta(hours=4)).isoformat() if isinstance(data["date"], datetime) else date_str
        
        with get_db_cursor() as cur:
            cur.execute("""
                INSERT INTO events (id, title, slug, description, start_date, end_date, image_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                evt_id, title, slug, data["description"],
                date_str, end_date, data["image_url"]
            ))
            
            # Businesses
            for biz_id in data.get("business_ids", []):
                cur.execute("""
                    INSERT INTO event_businesses (event_id, business_id, is_confirmed)
                    VALUES (?, ?, 1)
                """, (evt_id, biz_id))
                
        return self.get_by_id(evt_id)

    def update(self, event_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        # Check if exists
        if not self.get_by_id(event_id):
            return None
        
        fields = []
        params = []
        if "title" in data:
            fields.append("title = ?")
            params.append(data["title"])
            fields.append("slug = ?")
            params.append(data["title"].lower().replace(" ", "-"))
        if "description" in data:
            fields.append("description = ?")
            params.append(data["description"])
        if "date" in data:
            date_str = data["date"].isoformat() if isinstance(data["date"], datetime) else data["date"]
            fields.append("start_date = ?")
            params.append(date_str)
        if "image_url" in data:
            fields.append("image_url = ?")
            params.append(data["image_url"])
            
        if fields:
            params.append(event_id)
            with get_db_cursor() as cur:
                cur.execute(f"UPDATE events SET {', '.join(fields)} WHERE id = ?", params)
        
        if "business_ids" in data:
            with get_db_cursor() as cur:
                cur.execute("DELETE FROM event_businesses WHERE event_id = ?", (event_id,))
                for biz_id in data["business_ids"]:
                    cur.execute("INSERT INTO event_businesses (event_id, business_id, is_confirmed) VALUES (?, ?, 1)", (event_id, biz_id))
                    
        return self.get_by_id(event_id)

    def delete(self, event_id: str) -> bool:
        with get_db_cursor() as cur:
            # Check if exists
            cur.execute("SELECT id FROM events WHERE id = ? AND is_active = 1", (event_id,))
            if not cur.fetchone():
                return False
            cur.execute("UPDATE events SET is_active = 0 WHERE id = ?", (event_id,))
            return True

    def _get_event_businesses(self, event_id: str) -> List[str]:
        with get_db_cursor() as cur:
            cur.execute("SELECT business_id FROM event_businesses WHERE event_id = ?", (event_id,))
            return [row[0] for row in cur.fetchall()]

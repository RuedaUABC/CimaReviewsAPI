from typing import List, Optional, Dict, Any
from database.db_sqlite import get_db_cursor
import uuid

class ReportRepository:
    def get_all(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT * FROM reports
                ORDER BY created_at DESC
                LIMIT ? OFFSET ?
            """, (limit, skip))
            return [dict(row) for row in cur.fetchall()]

    def get_by_id(self, report_id: str) -> Optional[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("SELECT * FROM reports WHERE id = ?", (report_id,))
            row = cur.fetchone()
            if not row:
                return None
            return dict(row)

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        report_id = str(uuid.uuid4().hex[:32])
        with get_db_cursor() as cur:
            cur.execute("""
                INSERT INTO reports (id, reason, reporter_id, reported_user_id, business_id, review_id, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                report_id, data["reason"], data["reporter_id"],
                data["reported_user_id"], data.get("business_id"),
                data.get("review_id"), "PENDING"
            ))
        return self.get_by_id(report_id)

    def update(self, report_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        fields = []
        params = []
        if "reason" in data:
            fields.append("reason = ?")
            params.append(data["reason"])
        if "status" in data:
            fields.append("status = ?")
            params.append(str(data["status"].value if hasattr(data["status"], 'value') else data["status"]))
        if "resolution" in data:
            fields.append("resolution = ?")
            params.append(data["resolution"])
            import datetime
            fields.append("resolved_at = ?")
            params.append(datetime.datetime.now().isoformat())
            
        if fields:
            params.append(report_id)
            with get_db_cursor() as cur:
                cur.execute(f"UPDATE reports SET {', '.join(fields)} WHERE id = ?", params)
        return self.get_by_id(report_id)

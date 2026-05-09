from typing import Optional, List, Dict, Any
from database.db_sqlite import get_db_cursor, get_user_by_id
import json

class UserRepository:
    def get_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        return get_user_by_id(user_id)

    def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        from database.db_sqlite import get_user_by_email
        return get_user_by_email(email)

    def update(self, user_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        # Map fields to DB columns
        db_data = {}
        if "name" in data: db_data["name"] = data["name"]
        if "email" in data: db_data["email"] = data["email"]
        if "avatar_url" in data: db_data["avatar_url"] = data["avatar_url"]
        
        if not db_data:
            return self.get_by_id(user_id)

        set_clause = ", ".join([f"{k} = ?" for k in db_data.keys()])
        params = list(db_data.values())
        params.append(user_id)

        with get_db_cursor() as cur:
            cur.execute(f"UPDATE users SET {set_clause} WHERE id = ?", params)
            
            # Handle roles if provided
            if "roles" in data:
                # Delete existing roles
                cur.execute("DELETE FROM user_roles WHERE user_id = ?", (user_id,))
                # Insert new roles
                for role in data["roles"]:
                    cur.execute("INSERT INTO user_roles (user_id, role_name) VALUES (?, ?)", (user_id, role))
        
        return self.get_by_id(user_id)

    def list_users(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        with get_db_cursor() as cur:
            cur.execute("SELECT * FROM users LIMIT ? OFFSET ?", (limit, skip))
            users = [dict(row) for row in cur.fetchall()]
            
            # Fetch roles for each user
            for user in users:
                cur.execute("SELECT role_name FROM user_roles WHERE user_id = ?", (user["id"],))
                user["roles"] = [row[0] for row in cur.fetchall()]
            
            return users

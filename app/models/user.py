from datetime import datetime
from typing import List, Optional

class User:
    """
    Modelo de Usuario (representación en Python).
    Nota: La persistencia se maneja en UserRepository usando SQLite.
    """
    def __init__(
        self,
        id: str,
        email: str,
        name: str,
        hashed_password: str,
        created_at: datetime,
        updated_at: datetime,
        roles: List[str] = None,
        is_active: bool = True,
        is_banned: bool = False,
        avatar_url: Optional[str] = None
    ):
        self.id = id
        self.email = email
        self.name = name
        self.hashed_password = hashed_password
        self.created_at = created_at
        self.updated_at = updated_at
        self.roles = roles or []
        self.is_active = is_active
        self.is_banned = is_banned
        self.avatar_url = avatar_url

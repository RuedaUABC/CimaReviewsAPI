from app.core.security import get_password_hash

passwords = ["admin123", "demo123", "password123"]
for p in passwords:
    print(f"{p}: {get_password_hash(p)}")

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
hash = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewKyV9Z7gJHcQKqK"

print(f"admin123: {pwd_context.verify('admin123', hash)}")
print(f"demo123: {pwd_context.verify('demo123', hash)}")
print(f"admin: {pwd_context.verify('admin', hash)}")

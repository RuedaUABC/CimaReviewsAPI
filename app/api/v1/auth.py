from fastapi import APIRouter, HTTPException, Depends, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta

from app.schemas.auth import RegisterRequest, LoginRequest, RefreshTokenRequest, LoginResponse
from app.schemas.user import UserResponse
from app.core.security import get_password_hash, verify_password, create_access_token, create_refresh_token
from app.core.config import settings
from app.api.deps.auth import get_current_user
from database.db_sqlite import create_user, get_user_by_email, create_session, get_db_cursor

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(data: RegisterRequest):
    existing_user = get_user_by_email(data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado"
        )
    
    hashed_password = get_password_hash(data.password)
    user_id = create_user(data.name, data.email, hashed_password)
    
    # We need to fetch the user to return
    # Since sqlite operations are fast, we just query it
    user = get_user_by_email(data.email)
    
    return {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "roles": user["roles"],
        "created_at": user["created_at"]
    }

@router.post("/login", response_model=LoginResponse)
async def login(data: LoginRequest, request: Request):
    user = get_user_by_email(data.email)
    if not user or not verify_password(data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )
    
    access_token_expires = timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject=user["id"], expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(subject=user["id"])
    expires_at = datetime.utcnow() + access_token_expires
    
    # Register session
    create_session(
        user_id=user["id"],
        token=access_token,
        refresh_token=refresh_token,
        expires_at=expires_at,
        ip=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent")
    )
    
    return {
        "token": access_token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "roles": user["roles"],
            "created_at": user["created_at"]
        },
        "expires_at": expires_at
    }

@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    # In a real app we might invalidate the token in DB or cache
    return {"message": "Sesión cerrada correctamente"}

@router.post("/refresh", response_model=LoginResponse)
async def refresh(data: RefreshTokenRequest, request: Request):
    from jose import jwt, JWTError
    try:
        payload = jwt.decode(
            data.refresh_token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token no válido")
        user_id = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token no válido")
    
    from database.db_sqlite import get_user_by_id
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario no encontrado")
    
    access_token_expires = timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject=user["id"], expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(subject=user["id"])
    expires_at = datetime.utcnow() + access_token_expires
    
    create_session(
        user_id=user["id"],
        token=access_token,
        refresh_token=refresh_token,
        expires_at=expires_at,
        ip=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent")
    )
    
    return {
        "token": access_token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "roles": user["roles"],
            "created_at": user["created_at"]
        },
        "expires_at": expires_at
    }

@router.post("/change-password")
async def change_password(current_user: dict = Depends(get_current_user)):
    # Por implementar detalles reales (requiere request body con current y new password)
    return {"message": "Contraseña actualizada"}

@router.post("/forgot-password")
async def forgot_password():
    # Por implementar envío de correo
    return {"message": "Si el correo existe, se enviarán instrucciones"}

# Trigger reload

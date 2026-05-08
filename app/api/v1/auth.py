from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import timedelta

router = APIRouter()

@router.post("/register")
async def register():
    return {"message": "Register endpoint - por implementar"}

@router.post("/login")
async def login():
    return {"message": "Login endpoint - por implementar"}

@router.post("/logout")
async def logout():
    return {"message": "Logout endpoint - por implementar"}

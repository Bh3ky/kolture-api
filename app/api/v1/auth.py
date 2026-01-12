from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth import RegisterRequest, TokenResponse
from app.services.auth_service import register, login
from app.api.deps import get_db

router = APIRouter(prefix="/auth")

@router.post("/register")
def register_user(payload: RegisterRequest, db: Session = Depends(get_db)):
    user = register(db, payload)
    return {"id": user.id}

@router.post("/login", response_model=TokenResponse)
def login_user(payload: RegisterRequest, db: Session = Depends(get_db)):
    token = login(db, payload.email, payload.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token}
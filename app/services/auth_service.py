from sqlalchemy.orm import Session
from app.models.user import User, UserRole
from app.core.security import hash_password, verify_password, create_token

def register(db: Session, data):
    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        full_name=data.full_name,
        role=UserRole(data.role),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def login(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return create_token(str(user.id))
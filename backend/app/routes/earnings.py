from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from datetime import datetime
from app.db import SessionLocal
from app.models.models import Earning, User
from app.models.schemas import EarningIn, EarningOut
from jose import jwt, JWTError
import os

router = APIRouter()
oauth = OAuth2PasswordBearer(tokenUrl="/auth/token")
SECRET = os.getenv("SECRET_KEY", "dev")
ALGO = "HS256"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def current_user(token: str = Depends(oauth), db: Session = Depends(get_db)) -> User:
    try:
        data = jwt.decode(token, SECRET, algorithms=[ALGO])
        email = data.get("sub")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@router.post("", response_model=EarningOut)
def add_earning(payload: EarningIn, user: User = Depends(current_user), db: Session = Depends(get_db)):
    earning = Earning(user_id=user.id, source=payload.source, amount=payload.amount, occurred_at=payload.occurred_at, currency=payload.currency, meta=payload.meta)
    db.add(earning)
    db.commit()
    db.refresh(earning)
    return EarningOut(id=earning.id, source=earning.source, amount=earning.amount, currency=earning.currency, occurred_at=earning.occurred_at, meta=earning.meta)

@router.get("", response_model=list[EarningOut])
def list_earnings(user: User = Depends(current_user), db: Session = Depends(get_db)):
    earnings = db.query(Earning).filter(Earning.user_id == user.id).order_by(Earning.occurred_at.desc()).all()
    return [EarningOut(id=e.id, source=e.source, amount=e.amount, currency=e.currency, occurred_at=e.occurred_at, meta=e.meta) for e in earnings]

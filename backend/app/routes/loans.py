from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.models import User, Earning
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

@router.get("/eligibility")
def check_eligibility(user: User = Depends(current_user), db: Session = Depends(get_db)):
    earnings = db.query(Earning).filter(Earning.user_id == user.id).all()
    total = sum(e.amount for e in earnings)
    count = len(earnings)
    score = min(100, (count * 10) + (10 if total >= 5000 else 0))
    eligible = score >= 40
    max_amount = 0.0
    if eligible:
        max_amount = min(total * 0.25, 5000)
    return {
        "eligible": eligible,
        "score": score,
        "earnings_count": count,
        "earnings_total": total,
        "max_loan_amount": max_amount,
    }

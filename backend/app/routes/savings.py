from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.models import SavingsPot, User
from app.models.schemas import PotIn, PotOut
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

@router.post("", response_model=PotOut)
def create_pot(payload: PotIn, user: User = Depends(current_user), db: Session = Depends(get_db)):
    pot = SavingsPot(user_id=user.id, name=payload.name, target_amount=payload.target_amount, rule_type=payload.rule_type, rule_value=payload.rule_value)
    db.add(pot)
    db.commit()
    db.refresh(pot)
    return PotOut(id=pot.id, name=pot.name, target_amount=pot.target_amount, current_amount=pot.current_amount, rule_type=pot.rule_type, active=pot.active)

@router.get("", response_model=list[PotOut])
def list_pots(user: User = Depends(current_user), db: Session = Depends(get_db)):
    pots = db.query(SavingsPot).filter(SavingsPot.user_id == user.id).all()
    return [PotOut(id=p.id, name=p.name, target_amount=p.target_amount, current_amount=p.current_amount, rule_type=p.rule_type, active=p.active) for p in pots]

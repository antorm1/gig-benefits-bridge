from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    phone = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    earnings = relationship("Earning", back_populates="user", cascade="all,delete")
    pots = relationship("SavingsPot", back_populates="user", cascade="all,delete")

class Earning(Base):
    __tablename__ = "earnings"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    source = Column(String, index=True)
    amount = Column(Float)
    occurred_at = Column(DateTime, index=True)
    currency = Column(String, default="KES")
    meta = Column(String, nullable=True)
    user = relationship("User", back_populates="earnings")

class SavingsPot(Base):
    __tablename__ = "savings_pots"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, index=True)
    target_amount = Column(Float, nullable=True)
    current_amount = Column(Float, default=0)
    rule_type = Column(String, default="roundup")
    rule_value = Column(Float, default=1)
    active = Column(Integer, default=1)
    user = relationship("User", back_populates="pots")

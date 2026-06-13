from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserIn(BaseModel):
    email: str
    password: str
    full_name: str
    phone: Optional[str] = None

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class EarningIn(BaseModel):
    source: str
    amount: float
    occurred_at: datetime
    currency: str = "KES"
    meta: Optional[str] = None

class EarningOut(BaseModel):
    id: int
    source: str
    amount: float
    currency: str
    occurred_at: datetime
    meta: Optional[str]

class PotIn(BaseModel):
    name: str
    target_amount: Optional[float] = None
    rule_type: str = "roundup"
    rule_value: float = 1

class PotOut(BaseModel):
    id: int
    name: str
    target_amount: Optional[float]
    current_amount: float
    rule_type: str
    active: int

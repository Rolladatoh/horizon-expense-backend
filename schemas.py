# schemas.py
from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class ExpenseBase(BaseModel):
    title: str
    amount: float
    category: str | None = None
    date: str
    currency: str = "USD"   # ⭐ NEW FIELD

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseOut(ExpenseBase):
    id: int

    class Config:
        orm_mode = True


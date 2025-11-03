from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class TransactionBase(BaseModel):
    description: str
    amount: float
    category: Optional[str] = None
    is_expense: bool = True

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    date: datetime

    class Config:
        orm_mode = True


class AccountBase(BaseModel):
    name: str
    balance: float = 0.0

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: int
    transactions: List[Transaction] = []

    class Config:
        orm_mode = True


class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    accounts: List[Account] = []

    class Config:
        orm_mode = True
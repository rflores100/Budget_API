from . import models, schemas
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from app.auth import get_password_hash

# For User
def create_user(user: schemas.UserCreate, db: Session):
    # add hashed password here
    hashed_password = get_password_hash(user.password)
    new_user = models.User(
        username = user.username,
        email = user.email,
        password = hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_user(user_id: int, db: Session):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(email: str, db: Session):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_username(username: str, db: Session):
    return db.query(models.User).filter(models.User.username == username).first()

def delete_user(user_id: int, db: Session):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    db.delete(user)
    db.commit()
    return

# For Account
def create_account(account: schemas.AccountCreate, user_id: int, db: Session):
    new_account = models.Account(**account.model_dump(), owner_id = user_id)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account

def get_account(account_id: int, db: Session):
    return db.query(models.Account).filter(models.Account.id == account_id).first()

def get_accounts_by_user(user_id: int, db: Session):
    return db.query(models.Account).filter(models.Account.owner_id == user_id).all()


def delete_account(account_id: int, db: Session):
    account = db.query(models.Account).filter(models.Account.id == account_id).first()
    db.delete(account)
    db.commit()
    return

# For Transaction
def create_transaction(transaction: schemas.TransactionCreate, account_id: int, db: Session):
    new_transaction = models.Transaction(**transaction.model_dump(), account_id = account_id, date = datetime.now(timezone.utc))
    db.add(new_transaction)
    
    # Update account balance
    account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if account:
        if new_transaction.is_expense:
            account.balance -= transaction.amount
        else:
            account.balance += transaction.amount

    db.commit()
    db.refresh(new_transaction)
    return new_transaction

def get_transaction(transaction_id: int, db: Session):
    return db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()

def get_transactions_by_account(account_id: int, db: Session):
    return db.query(models.Transaction).filter(models.Transaction.account_id == account_id).all()

def delete_transaction(transaction_id: int, db: Session):
    transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    db.delete(transaction)
    db.commit()
    return
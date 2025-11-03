from fastapi import APIRouter, Depends, HTTPException
from app import crud, schemas
from app.database import get_db
from app.auth import get_current_user
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix="/accounts/{account_id}/transactions", tags=["transactions"])

@router.post("/", response_model=schemas.TransactionCreate)
def create_transaction_for_account(transaction: schemas.TransactionCreate, account_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_account = crud.get_account(account_id, db)
    if not db_account or db_account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this account")
    return crud.create_transaction(transaction, account_id, db)

## FORMER FUNCTION ##
# def create_transaction_for_account(transaction: schemas.TransactionCreate, account_id: int, db: Session = Depends(get_db)):
#     return crud.create_transaction(transaction, account_id, db)

@router.get("/{transaction_id}", response_model=schemas.Transaction)
def get_transaction_by_id(transaction_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_transaction = crud.get_transaction(transaction_id, db)
    if not db_transaction or db_transaction.account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this transaction")
    return db_transaction

@router.get("/", response_model=List[schemas.Transaction])
def get_transactions_for_account(account_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_account = crud.get_account(account_id, db)
    if not db_account or db_account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this transaction")
    return crud.get_transactions_by_account(account_id, db)

@router.delete("/{transaction_id}", status_code=204)
def delete_transaction_by_id(transaction_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_transaction = crud.get_transaction(transaction_id, db)
    if not db_transaction or db_transaction.account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this transaction")
    return crud.delete_transaction(transaction_id, db)
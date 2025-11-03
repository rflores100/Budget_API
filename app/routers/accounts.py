from fastapi import APIRouter, Depends, HTTPException
from app import crud, schemas
from app.database import get_db
from app.auth import get_current_user
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix="/users/{user_id}/accounts", tags=["accounts"])

@router.post("/", response_model=schemas.Account)
def create_account_for_user(account: schemas.AccountCreate, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.create_account(account, current_user.id, db)

## FORMER FUNCTION ##
# def create_account_for_user(account: schemas.AccountCreate, user_id: int, db: Session = Depends(get_db)):
#     return crud.create_account(account, user_id, db)

@router.get("/{account_id}", response_model=schemas.Account)
def get_account_by_id(account_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_account = crud.get_account(account_id, db)
    if not db_account or db_account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this account")
    return db_account

@router.get("/", response_model=List[schemas.Account])
def get_accounts_for_user(current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.get_accounts_by_user(current_user.id, db)

## FORMER FUNCTION ##
# def get_accounts_for_user(user_id: int, db: Session = Depends(get_db)):
#     return crud.get_accounts_by_user(user_id, db)

@router.delete("/{account_id}", status_code=204)
def delete_account_by_id(account_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_account = crud.get_account(account_id, db)
    if not db_account or db_account.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this account")
    return crud.delete_account(account_id, db)

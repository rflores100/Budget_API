from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, accounts, transactions, auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Budget API", version="1.0.0")

@app.get("/")
def home():
    return {"message": "Welcome to the Budget API"}
    

app.include_router(users.router)
app.include_router(accounts.router)
app.include_router(transactions.router)
app.include_router(auth_router.router)

# main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import database
from models import User, Expense
import schemas
from auth import create_user, authenticate

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)


@app.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    return authenticate(db, user.username, user.password)


@app.post("/expense/add")
def add_expense(exp: schemas.ExpenseCreate, user_id: int, db: Session = Depends(get_db)):
    # exp now includes currency
    new_exp = Expense(
        title=exp.title,
        amount=exp.amount,
        category=exp.category,
        date=exp.date,
        currency=exp.currency,
        user_id=user_id
    )
    db.add(new_exp)
    db.commit()
    db.refresh(new_exp)
    return new_exp


@app.get("/expense/all", response_model=list[schemas.ExpenseOut])
def get_expenses(user_id: int, db: Session = Depends(get_db)):
    return db.query(Expense).filter(Expense.user_id == user_id).all()


@app.delete("/expense/delete/{exp_id}")
def delete_expense(exp_id: int, db: Session = Depends(get_db)):
    db.query(Expense).filter(Expense.id == exp_id).delete()
    db.commit()
    return {"status": "deleted"}

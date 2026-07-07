from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas import UserCreate, UserPatch, UserResponse, UserLogin, Token
from app import crud
from app.models import User
from app.auth import verify_password, create_access_token

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/login", response_model=Token)
def login(user_login: UserLogin, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == user_login.username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    if not verify_password(user_login.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    access_token = create_access_token(data={"sub": user.username})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.post("/users",response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)


@app.get("/users",response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return crud.get_users(db)


@app.get("/users/{user_id}",response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = crud.get_user(db, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user

@app.get("/users/limit/{count}", response_model=list[UserResponse])
def get_users(count: int, db: Session = Depends(get_db)):
    return db.query(User).limit(count).all()


@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    updated_user = crud.update_user(db, user_id, user)

    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")

    return updated_user


@app.patch("/users/{user_id}", response_model=UserResponse)
def patch_user(user_id: int, user: UserPatch, db: Session = Depends(get_db)):
    patched_user = crud.patch_user(db, user_id, user)

    if not patched_user:
        raise HTTPException(status_code=404, detail="User not found")

    return patched_user


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    deleted_user = crud.delete_user(db, user_id)

    if not deleted_user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User deleted successfully"}
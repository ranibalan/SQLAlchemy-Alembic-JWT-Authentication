from sqlalchemy.orm import Session
from app.models import User
from app.schemas import UserCreate, UserPatch
from app.auth import hash_password


def create_user(db: Session, user: UserCreate):

    db_user = User(
        emp_id=user.emp_id,
        name=user.name,
        email=user.email,
        phone=user.phone,
        age=user.age,
        username=user.username,
        hashed_password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session):
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def delete_user(db: Session, user_id: int):

    user = db.query(User).filter(User.id == user_id).first()

    if user:
        db.delete(user)
        db.commit()

    return user


def update_user(db: Session, user_id: int, user_data: UserCreate):
    user = db.query(User).filter(User.id == user_id).first()

    if user:
        user.emp_id = user_data.emp_id
        user.name = user_data.name
        user.email = user_data.email
        user.phone = user_data.phone
        user.age = user_data.age
        user.username=user_data.username,
        user.hashed_password=hash_password(user_data.password)

        db.commit()
        db.refresh(user)

    return user

def patch_user(db: Session, user_id: int, user_data: UserPatch):
    user = db.query(User).filter(User.id == user_id).first()

    if user:
        update_data = user_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)

    return user
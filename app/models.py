from sqlalchemy import Column, Integer, String
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id =    Column(Integer, primary_key=True, index=True)
    emp_id = Column(Integer)
    name =  Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    age =   Column(Integer, nullable=True)
    username = Column(String(50), unique=True, nullable=True)
    hashed_password = Column(String(255), nullable=True)


    
from pydantic import BaseModel


class UserCreate(BaseModel):
    emp_id: int
    name: str
    email: str
    phone: str
    age: int
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class UserPatch(BaseModel):
    emp_id: int | None = None
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    age: int | None = None
    


class UserResponse(BaseModel):
    id: int
    emp_id: int | None = None
    name: str
    email: str
    phone: str | None = None
    age: int | None = None
    username: str | None = None

    class Config:
        from_attributes = True
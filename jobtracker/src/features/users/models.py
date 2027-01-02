from pydantic import BaseModel, EmailStr
from sqlmodel import Field, SQLModel

class UserBase(BaseModel):
    username: str = Field(min_length=1, unique=True, index=True)
    email: EmailStr = Field(index=True, unique=True)
    full_name: str | None = None

class User(UserBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    hashed_password = str

class UserCreate(UserBase):
    password: str = Field(min_length=8)

# This is what the API returns, thus without the id
class UserPublic(UserBase):
    id: int

# TOKEN
class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
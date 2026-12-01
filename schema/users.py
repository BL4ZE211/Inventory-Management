from pydantic import BaseModel, EmailStr, ConfigDict
from models.users import UserRole
from uuid import UUID
from datetime import datetime


class User(BaseModel):
    name: str
    password: str
    email: EmailStr
    role: UserRole = UserRole.STAFF

class UserCreated(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    role: UserRole
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class login(BaseModel):
    email: EmailStr
    password: str

class TokenData(BaseModel):
    id: UUID
    role: UserRole

class Userdata(BaseModel):
    name: str
    role: UserRole

    model_config = ConfigDict(from_attributes=True)

class UpdateUser(BaseModel):
    name : str | None
    email : str | None

class UpdatePassword(BaseModel) : 
    email : EmailStr 
    current_password : str 
    new_password : str 

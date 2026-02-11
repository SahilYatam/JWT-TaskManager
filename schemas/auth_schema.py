from pydantic import BaseModel, Field, EmailStr
from uuid import UUID


class CreateUser(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    password: str = Field(..., min_length=1)


class UserLogin (BaseModel):
    email: EmailStr
    password: str

class UserResponse (BaseModel):
    id: UUID
    name: str
    email: EmailStr

    class Config:
        from_attributes = True

class AuthResponse(BaseModel):
    message: str
    user: UserResponse
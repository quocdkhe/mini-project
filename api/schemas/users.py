from pydantic import BaseModel, Field
from fastapi import Form
from typing import Literal

class UserSchema(BaseModel):
    name: str = Field(max_length=50)
    phone: str = Field(max_length=50)
    email: str = Field(max_length=50)
    role: Literal["admin", "doctor", "patient"]
    password: str = Field(max_length=255)
    avatar: str = Field(max_length=255)


class Admin(BaseModel):
    name: str = Field(max_length=50)
    phone: str = Field(max_length=50)
    email: str = Field(max_length=50)
    role: Literal["admin"] = "admin"
    password: str = Field(max_length=255)
    avatar: str = Field(max_length=255)


class UserUpdate(BaseModel):
    name: str = Field(max_length=50)
    phone: str = Field(max_length=50)
    email: str = Field(max_length=50)

def parse_user_update(
    name: str = Form(..., max_length=50),
    phone: str = Form(..., max_length=50),
    email: str = Form(..., max_length=50)
) -> UserUpdate:
    return UserUpdate(name=name, phone=phone, email=email)

class LoginRequest(BaseModel):
    email: str
    password: str

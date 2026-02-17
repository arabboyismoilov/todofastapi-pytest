from pydantic import BaseModel
from datetime import datetime


class SignUpDto(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    created_at: datetime


class LoggedUser(BaseModel):
    user_id: int

    model_config = {
        "from_attributes": True
    }


class LoginDto(BaseModel):
    username: str
    password: str


class LoginResponseDto(BaseModel):
    access_token: str
"""
认证相关 Pydantic 模型
"""
from pydantic import BaseModel, Field


class RegisterRequest(BaseModel):
    phone: str = Field(..., max_length=20)
    password: str = Field(..., min_length=6)
    role: str = Field(default="student")  # student | parent


class LoginRequest(BaseModel):
    phone: str = Field(..., max_length=20)
    password: str = Field(...)


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    role: str


class UserInfo(BaseModel):
    id: str
    phone: str | None
    role: str
    nickname: str
    avatar_url: str

    class Config:
        from_attributes = True

"""
用户模型
对应 users 表
"""
import uuid
from datetime import datetime
from enum import Enum
from sqlmodel import Field, SQLModel


class UserRole(str, Enum):
    STUDENT = "student"
    PARENT = "parent"


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    phone: str | None = Field(default=None, max_length=20, unique=True, index=True)
    password_hash: str | None = Field(default=None, max_length=255)
    role: UserRole = Field(default=UserRole.STUDENT)
    wx_openid: str | None = Field(default=None, max_length=64)
    alipay_user_id: str | None = Field(default=None, max_length=64)
    google_id: str | None = Field(default=None, max_length=64)
    github_id: str | None = Field(default=None, max_length=64)
    nickname: str = Field(default="", max_length=100)
    avatar_url: str = Field(default="", max_length=500)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

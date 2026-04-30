"""
成就模型
对应 achievements 表
"""
import uuid
from datetime import datetime
from sqlmodel import Field, SQLModel


class Achievement(SQLModel, table=True):
    __tablename__ = "achievements"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    name: str = Field(max_length=100)
    description: str | None = Field(default=None)
    icon: str | None = Field(default=None, max_length=200)  # 图标 URL 或名称
    criteria: str | None = Field(default=None)  # 解锁条件 JSON
    created_at: datetime = Field(default_factory=datetime.utcnow)

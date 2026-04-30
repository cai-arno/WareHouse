"""
笔记模型
对应 notes 表
"""
import uuid
from datetime import datetime
from sqlmodel import Field, SQLModel


class Note(SQLModel, table=True):
    __tablename__ = "notes"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(index=True)
    title: str = Field(max_length=200)
    content: str | None = Field(default=None)
    template_type: str = Field(max_length=20)
    share_code: str | None = Field(default=None, unique=True, index=True)
    is_shared: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
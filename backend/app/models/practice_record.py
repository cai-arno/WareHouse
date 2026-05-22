"""
练习记录模型
对应 practice_records 表
"""
from datetime import datetime
from sqlmodel import Field, SQLModel


class PracticeRecord(SQLModel, table=True):
    __tablename__ = "practice_records"

    id: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    chapter_id: str = Field(foreign_key="chapters.id", index=True)
    total: int = Field(default=0)
    correct: int = Field(default=0)
    score: float = Field(default=0.0)
    is_passed: bool = Field(default=False)
    submitted_at: datetime | None = Field(default=None)

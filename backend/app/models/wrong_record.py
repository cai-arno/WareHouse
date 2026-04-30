from sqlmodel import SQLModel, Field
from typing import Optional


class WrongRecord(SQLModel, table=True):
    """错题记录模型"""
    __tablename__ = "wrong_records"

    id: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="users.id", description="用户ID")
    question_id: str = Field(foreign_key="questions.id", description="题目ID")
    wrong_answer: str = Field(description="错误答案")
    correct_answer: str = Field(description="正确答案")
    wrong_reason: Optional[str] = Field(default=None, description="错误原因")
    is_reviewed: bool = Field(default=False, description="是否已复习")
    created_at: Optional[str] = Field(default=None, description="创建时间")
    reviewed_at: Optional[str] = Field(default=None, description="复习时间")

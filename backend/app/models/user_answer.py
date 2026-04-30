"""
用户答题记录模型
对应 user_answers 表
"""
from datetime import datetime
from sqlmodel import Field, SQLModel


class UserAnswer(SQLModel, table=True):
    __tablename__ = "user_answers"

    id: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    question_id: str = Field(foreign_key="questions.id", index=True)
    user_answer: str = Field()
    is_correct: bool = Field()
    answered_at: datetime | None = Field(default=None)

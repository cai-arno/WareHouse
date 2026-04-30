from sqlmodel import SQLModel, Field
from typing import Optional


class QuestionOption(SQLModel, table=True):
    """题目选项模型"""
    __tablename__ = "question_options"

    id: str = Field(primary_key=True)
    question_id: str = Field(foreign_key="questions.id", description="所属题目ID")
    option_label: str = Field(max_length=1, description="选项标签如A/B/C/D")
    option_content: str = Field(description="选项内容")

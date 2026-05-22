"""
题目相关 Pydantic 模型
"""
from pydantic import BaseModel
from typing import Optional


class QuestionOptionOut(BaseModel):
    id: Optional[str] = None
    option_label: str
    option_content: str

    class Config:
        from_attributes = True


class QuestionOut(BaseModel):
    id: str
    content: str
    answer: str
    analysis: Optional[str]
    difficulty: int
    question_type: str
    source: Optional[str]
    source_year: Optional[int]
    score: Optional[int] = 5
    chapter_id: str
    options: list[QuestionOptionOut] = []

    class Config:
        from_attributes = True


class QuestionListOut(BaseModel):
    total: int
    questions: list[QuestionOut]


class ChapterOut(BaseModel):
    id: str
    name: str
    subject: str
    grade: int
    order_index: int
    parent_id: Optional[str]
    exam_weight: Optional[str]

    class Config:
        from_attributes = True

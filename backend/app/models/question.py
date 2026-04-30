from enum import Enum
from typing import Optional
from sqlmodel import SQLModel, Field


class QuestionType(str, Enum):
    """题目类型枚举"""
    SINGLE_CHOICE = "single_choice"   # 单选题
    MULTIPLE_CHOICE = "multiple_choice"  # 多选题
    FILL_BLANK = "fill_blank"  # 填空题
    TRUE_FALSE = "true_false"  # 判断题
    # 兼容旧数据中的其他格式
    FILL = "fill_blank"  # 填空题（兼容旧数据）
    CHOICE = "single_choice"  # 选择题（兼容旧数据）


class Question(SQLModel, table=True):
    """题目模型 - 对应数据库questions表"""
    __tablename__ = "questions"

    id: str = Field(primary_key=True)
    content: str = Field(description="题目内容")
    answer: str = Field(description="正确答案")
    analysis: Optional[str] = Field(default="", description="题目解析")
    difficulty: int = Field(default=1, description="难度等级：1简单/2中等/3困难")
    question_type: str = Field(description="题目类型：single_choice/multiple_choice/fill_blank/true_false")
    source: Optional[str] = Field(default=None, max_length=200, description="来源")
    source_year: Optional[int] = Field(default=None, description="来源年份")
    source_type: Optional[str] = Field(default=None, description="来源类型")
    score: Optional[int] = Field(default=5, description="分值")
    chapter_id: str = Field(foreign_key="chapters.id", description="所属章节ID")
    created_at: Optional[str] = Field(default=None, description="创建时间")


class QuestionOption(SQLModel, table=True):
    """题目选项模型 - 对应数据库question_options表"""
    __tablename__ = "question_options"

    id: str = Field(primary_key=True)
    question_id: str = Field(foreign_key="questions.id", description="所属题目ID")
    option_label: str = Field(max_length=1, description="选项标签如A/B/C/D")
    option_content: str = Field(description="选项内容")

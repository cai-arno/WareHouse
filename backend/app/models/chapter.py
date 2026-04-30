from typing import Optional
from sqlmodel import SQLModel, Field


class Chapter(SQLModel, table=True):
    """章节模型 - 对应数据库chapters表"""
    __tablename__ = "chapters"

    id: str = Field(primary_key=True)
    name: str = Field(max_length=100, description="章节名称")
    subject: str = Field(max_length=50, description="所属学科：语文/数学/英语/物理/化学/历史/道法")
    grade: int = Field(description="年级：7/8/9")
    order_index: int = Field(default=0, description="排序序号")
    parent_id: Optional[str] = Field(default=None, foreign_key="chapters.id", description="父章节ID")
    exam_weight: Optional[str] = Field(default=None, max_length=50, description="考试权重")
    created_at: Optional[str] = Field(default=None, description="创建时间")

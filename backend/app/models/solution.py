from typing import Optional
from sqlmodel import SQLModel, Field


class Solution(SQLModel, table=True):
    """解题思路模型 - 对应数据库solutions表"""
    __tablename__ = "solutions"

    id: str = Field(primary_key=True)
    question_id: str = Field(foreign_key="questions.id", description="关联题目ID")
    title: str = Field(max_length=200, description="思路标题")
    content: str = Field(description="详细解题思路")
    approach: str = Field(max_length=50, description="解法类型：几何/代数/归纳/演绎/类比等")
    step_by_step: Optional[str] = Field(default=None, description="分步解析（JSON格式）")
    key_point: Optional[str] = Field(default=None, description="关键知识点")
    difficulty: int = Field(default=1, description="适用难度等级")
    view_count: int = Field(default=0, description="查看次数")
    created_at: Optional[str] = Field(default=None, description="创建时间")
    updated_at: Optional[str] = Field(default=None, description="更新时间")

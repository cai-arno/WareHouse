from typing import Optional, List
from sqlmodel import SQLModel, Field


class Subject(SQLModel, table=True):
    """学科模型"""
    __tablename__ = "subjects"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=50, description="学科名称")
    code: str = Field(max_length=20, description="学科代码，如 chinese/math/english")
    description: Optional[str] = Field(default=None, description="学科描述")
    is_active: bool = Field(default=True, description="是否启用")

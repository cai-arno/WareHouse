"""
家长孩子绑定模型
对应 parent_child_bindings 表
"""
from datetime import datetime
from sqlmodel import Field, SQLModel


class ParentChildBinding(SQLModel, table=True):
    __tablename__ = "parent_child_bindings"

    id: str = Field(primary_key=True)
    parent_id: str = Field(foreign_key="users.id", index=True)
    student_id: str = Field(foreign_key="users.id", index=True)
    created_at: datetime | None = Field(default=None)
    status: str = Field(default="active")

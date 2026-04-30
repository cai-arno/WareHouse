"""
成就相关 Pydantic 模型
"""
from pydantic import BaseModel
from typing import Optional


class AchievementOut(BaseModel):
    id: str
    name: str
    description: Optional[str]
    icon: Optional[str]
    criteria: Optional[str]

    class Config:
        from_attributes = True


class AchievementWithStatus(BaseModel):
    id: str
    name: str
    description: Optional[str]
    icon: Optional[str]
    criteria: Optional[str]
    is_unlocked: bool
    progress: int
    unlocked_at: Optional[str]


class AchievementListOut(BaseModel):
    total: int
    achievements: list[AchievementWithStatus]
"""
用户成就模型
对应 user_achievements 表
"""
import uuid
from datetime import datetime
from sqlmodel import Field, SQLModel


class UserAchievement(SQLModel, table=True):
    __tablename__ = "user_achievements"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    achievement_id: str = Field(foreign_key="achievements.id", index=True)
    unlocked_at: datetime = Field(default_factory=datetime.utcnow)

"""
宠物模型
对应 pets 表
"""
import uuid
from datetime import datetime
from enum import Enum
from sqlmodel import Field, SQLModel


class PetType(str, Enum):
    CAT = "cat"       # 学霸猫
    MOUSE = "mouse"   # 勤学鼠
    BEAR = "bear"     # 智慧熊


class Pet(SQLModel, table=True):
    __tablename__ = "pets"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    name: str = Field(default="我的宠物", max_length=50)
    pet_type: PetType = Field(default=PetType.CAT)
    hunger: int = Field(default=80, ge=0, le=100)  # 饱食度 0-100
    mood: int = Field(default=80, ge=0, le=100)    # 心情 0-100
    experience: int = Field(default=0, ge=0)       # 经验值
    level: int = Field(default=1, ge=1)            # 等级
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
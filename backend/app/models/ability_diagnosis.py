"""
能力诊断模型
对应 ability_diagnoses 表
"""
import uuid
from datetime import datetime
from sqlmodel import Field, SQLModel


class AbilityDiagnosis(SQLModel, table=True):
    __tablename__ = "ability_diagnoses"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(index=True)
    understanding: int = Field(default=0)
    memory: int = Field(default=0)
    calculation: int = Field(default=0)
    application: int = Field(default=0)
    analysis: int = Field(default=0)
    innovation: int = Field(default=0)
    total_score: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)
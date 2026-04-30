"""
能力诊断 Pydantic 模型
"""
from pydantic import BaseModel
from datetime import datetime


class AbilityScores(BaseModel):
    understanding: int = 0
    memory: int = 0
    calculation: int = 0
    application: int = 0
    analysis: int = 0
    innovation: int = 0


class AbilityDiagnosisCreate(BaseModel):
    understanding: int = 0
    memory: int = 0
    calculation: int = 0
    application: int = 0
    analysis: int = 0
    innovation: int = 0


class AbilityDiagnosisOut(BaseModel):
    id: str
    scores: AbilityScores
    total_score: int
    created_at: str

    class Config:
        from_attributes = True


class AbilityDiagnosisListOut(BaseModel):
    total: int
    diagnoses: list[AbilityDiagnosisOut]


class AbilityRadarOut(BaseModel):
    labels: list[str]
    data: list[int]


class WeakAbility(BaseModel):
    name: str
    score: int
    level: str


class WeaknessOut(BaseModel):
    abilities: list[WeakAbility]


class RecommendOut(BaseModel):
    subject: str
    chapter_id: str
    reason: str


class RecommendListOut(BaseModel):
    recommendations: list[RecommendOut]
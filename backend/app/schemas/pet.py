"""
宠物相关 Pydantic 模型
"""
from pydantic import BaseModel
from typing import Optional


class PetOut(BaseModel):
    id: str
    name: str
    pet_type: str
    hunger: int
    mood: int
    experience: int
    level: int
    created_at: str

    class Config:
        from_attributes = True


class PetListOut(BaseModel):
    total: int
    pets: list[PetOut]


class PetFeedRequest(BaseModel):
    pet_id: str


class PetFeedResponse(BaseModel):
    pet_id: str
    hunger: int
    mood: int
    experience: int
    level: int
    message: str
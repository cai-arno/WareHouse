"""
宠物相关 Pydantic 模型
"""
from pydantic import BaseModel, Field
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


class PetLevelOut(BaseModel):
    pet_id: str
    level: int
    experience: int
    next_level_exp: int


class PetExchangeRequest(BaseModel):
    pet_id: str
    item_type: str = Field(description="道具类型: food_1/food_2/toy_1")  # food_1=猫粮, food_2=小鱼干, toy_1=逗猫棒


class PetExchangeResponse(BaseModel):
    pet_id: str
    hunger: int
    mood: int
    experience: int
    level: int
    message: str
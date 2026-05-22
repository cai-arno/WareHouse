"""
宠物接口
GET  /api/v1/pets              - 获取用户宠物列表
POST /api/v1/pets/feed         - 喂养宠物
GET  /api/v1/pets/{id}/status  - 获取宠物状态
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.models.pet import Pet
from app.schemas.pet import PetOut, PetListOut, PetFeedRequest, PetFeedResponse, PetLevelOut, PetExchangeRequest, PetExchangeResponse
from app.api.v1.auth import get_current_user_id
from app.database import get_session

router = APIRouter(prefix="/pets", tags=["宠物"])


@router.get("", response_model=PetListOut)
def list_pets(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取用户宠物列表"""
    pets = session.exec(
        select(Pet).where(Pet.user_id == user_id)
    ).all()

    return PetListOut(
        total=len(pets),
        pets=[
            PetOut(
                id=p.id,
                name=p.name,
                pet_type=p.pet_type.value,
                hunger=p.hunger,
                mood=p.mood,
                experience=p.experience,
                level=p.level,
                created_at=p.created_at.isoformat() if p.created_at else "",
            )
            for p in pets
        ],
    )


@router.post("", response_model=PetOut)
def create_pet(
    pet_type: str = "cat",
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """创建新宠物（首次）"""
    from app.models.pet import PetType

    existing = session.exec(
        select(Pet).where(Pet.user_id == user_id)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="每个用户只能拥有一只宠物")

    pet_names = {"cat": "学霸猫", "mouse": "勤学鼠", "bear": "智慧熊"}
    pet = Pet(
        user_id=user_id,
        name=pet_names.get(pet_type, "我的宠物"),
        pet_type=PetType(pet_type) if pet_type in ["cat", "mouse", "bear"] else PetType.CAT,
    )
    session.add(pet)
    session.commit()
    session.refresh(pet)

    return PetOut(
        id=pet.id,
        name=pet.name,
        pet_type=pet.pet_type.value,
        hunger=pet.hunger,
        mood=pet.mood,
        experience=pet.experience,
        level=pet.level,
        created_at=pet.created_at.isoformat() if pet.created_at else "",
    )


@router.get("/{pet_id}/status", response_model=PetOut)
def get_pet_status(
    pet_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取宠物状态"""
    pet = session.get(Pet, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    if pet.user_id != user_id:
        raise HTTPException(status_code=403, detail="无权访问")

    return PetOut(
        id=pet.id,
        name=pet.name,
        pet_type=pet.pet_type.value,
        hunger=pet.hunger,
        mood=pet.mood,
        experience=pet.experience,
        level=pet.level,
        created_at=pet.created_at.isoformat() if pet.created_at else "",
    )


@router.get("/{pet_id}/level", response_model=PetLevelOut)
def get_pet_level(
    pet_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取宠物等级"""
    pet = session.get(Pet, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    if pet.user_id != user_id:
        raise HTTPException(status_code=403, detail="无权访问")

    return PetLevelOut(
        pet_id=pet.id,
        level=pet.level,
        experience=pet.experience,
        next_level_exp=100,
    )


@router.post("/feed", response_model=PetFeedResponse)
def feed_pet(
    req: PetFeedRequest,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """喂养宠物"""
    pet = session.get(Pet, req.pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    if pet.user_id != user_id:
        raise HTTPException(status_code=403, detail="无权访问")

    pet.hunger = min(100, pet.hunger + 10)
    pet.mood = min(100, pet.mood + 5)
    pet.experience += 5

    if pet.experience >= 100 and pet.level < 10:
        pet.level += 1
        pet.experience = 0

    session.commit()
    session.refresh(pet)

    return PetFeedResponse(
        pet_id=pet.id,
        hunger=pet.hunger,
        mood=pet.mood,
        experience=pet.experience,
        level=pet.level,
        message=f"喂养成功！{pet.name} 很开心",
    )
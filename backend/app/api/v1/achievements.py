"""
成就接口
GET  /api/v1/achievements           - 获取用户成就列表
GET  /api/v1/achievements/all      - 获取所有成就定义
GET  /api/v1/achievements/{id}     - 获取成就详情
POST /api/v1/achievements/{id}/unlock - 解锁成就
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.models.user_achievement import UserAchievement
from app.models.achievement import Achievement
from app.schemas.achievement import AchievementListOut, AchievementWithStatus, AchievementOut
from app.api.v1.auth import get_current_user_id
from app.database import get_session

router = APIRouter(prefix="/achievements", tags=["成就"])


@router.get("/all", response_model=list[AchievementOut])
def list_all_achievements(session: Session = Depends(get_session)):
    """获取所有成就定义"""
    achievements = session.exec(select(Achievement)).all()
    return [AchievementOut.model_validate(a) for a in achievements]


@router.get("", response_model=AchievementListOut)
def list_user_achievements(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取用户成就列表（含解锁状态）"""
    all_achievements = session.exec(select(Achievement)).all()
    user_achievements = session.exec(
        select(UserAchievement).where(UserAchievement.user_id == user_id)
    ).all()

    ua_map = {ua.achievement_id: ua for ua in user_achievements}

    result = []
    for a in all_achievements:
        ua = ua_map.get(a.id)
        result.append(AchievementWithStatus(
            id=a.id,
            name=a.name,
            description=a.description or "",
            icon=a.icon or "",
            criteria=a.criteria or "",
            is_unlocked=True if ua else False,
            progress=100 if ua else 0,
            unlocked_at=ua.unlocked_at.isoformat() if ua and ua.unlocked_at else None,
        ))

    return AchievementListOut(total=len(result), achievements=result)


@router.post("/{achievement_id}/unlock")
def unlock_achievement(
    achievement_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """解锁成就（自动触发）"""
    achievement = session.get(Achievement, achievement_id)
    if not achievement:
        raise HTTPException(status_code=404, detail="成就不存在")

    existing = session.exec(
        select(UserAchievement).where(
            UserAchievement.user_id == user_id,
            UserAchievement.achievement_id == achievement_id,
        )
    ).first()

    if existing:
        return {"status": "already_unlocked", "message": "成就已解锁"}

    ua = UserAchievement(
        user_id=user_id,
        achievement_id=achievement_id,
    )
    session.add(ua)
    session.commit()

    return {"status": "unlocked", "message": f"恭喜解锁成就：{achievement.name}"}


@router.get("/{achievement_id}", response_model=AchievementOut)
def get_achievement_detail(
    achievement_id: str,
    session: Session = Depends(get_session),
):
    """获取成就详情"""
    achievement = session.get(Achievement, achievement_id)
    if not achievement:
        raise HTTPException(status_code=404, detail="成就不存在")
    return AchievementOut.model_validate(achievement)
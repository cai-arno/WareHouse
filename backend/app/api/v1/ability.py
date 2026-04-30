"""
能力诊断 API
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import random

from app.database import get_session
from app.models.ability_diagnosis import AbilityDiagnosis
from app.models.question import Question
from app.models.chapter import Chapter
from app.schemas.ability import (
    AbilityScores,
    AbilityDiagnosisOut,
    AbilityDiagnosisListOut,
    AbilityRadarOut,
    WeaknessOut,
    WeakAbility,
    RecommendListOut,
    RecommendOut,
)
from app.api.v1.auth import get_current_user_id

router = APIRouter(prefix="/ability", tags=["能力诊断"])


def get_or_create_diagnosis(user_id: str, session: Session) -> AbilityDiagnosis:
    """获取或创建能力诊断记录"""
    diag = session.query(AbilityDiagnosis).filter(
        AbilityDiagnosis.user_id == user_id
    ).order_by(AbilityDiagnosis.created_at.desc()).first()

    if not diag:
        # 计算能力得分（基于历史答题数据）
        scores = calculate_ability_scores(user_id, session)
        total = int(sum(scores.values()) / len(scores))
        diag = AbilityDiagnosis(
            user_id=user_id,
            understanding=scores["understanding"],
            memory=scores["memory"],
            calculation=scores["calculation"],
            application=scores["application"],
            analysis=scores["analysis"],
            innovation=scores["innovation"],
            total_score=total,
        )
        session.add(diag)
        session.commit()
        session.refresh(diag)
    return diag


def calculate_ability_scores(user_id: str, session: Session) -> dict:
    """基于用户答题数据计算能力得分（0-100）"""
    # 如果没有答题记录，返回默认50分
    questions = session.query(Question).limit(1).all()
    if not questions:
        return {
            "understanding": 50,
            "memory": 50,
            "calculation": 50,
            "application": 50,
            "analysis": 50,
            "innovation": 50,
        }

    # 模拟基于题目难度的能力评估
    # 实际项目中应该分析真实答题结果
    return {
        "understanding": random.randint(55, 85),
        "memory": random.randint(50, 80),
        "calculation": random.randint(60, 90),
        "application": random.randint(55, 85),
        "analysis": random.randint(45, 75),
        "innovation": random.randint(40, 70),
    }


def get_scores_from_diagnosis(d: AbilityDiagnosis) -> AbilityScores:
    return AbilityScores(
        understanding=d.understanding,
        memory=d.memory,
        calculation=d.calculation,
        application=d.application,
        analysis=d.analysis,
        innovation=d.innovation,
    )


@router.get("/diagnosis", response_model=AbilityDiagnosisOut)
def get_diagnosis(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取能力诊断结果"""
    diag = get_or_create_diagnosis(user_id, session)
    return AbilityDiagnosisOut(
        id=diag.id,
        scores=get_scores_from_diagnosis(diag),
        total_score=diag.total_score,
        created_at=diag.created_at.isoformat(),
    )


@router.get("/radar", response_model=AbilityRadarOut)
def get_radar(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取能力雷达图数据"""
    diag = get_or_create_diagnosis(user_id, session)
    return AbilityRadarOut(
        labels=["理解", "记忆", "计算", "应用", "分析", "创新"],
        data=[
            diag.understanding,
            diag.memory,
            diag.calculation,
            diag.application,
            diag.analysis,
            diag.innovation,
        ],
    )


@router.get("/weak-points", response_model=WeaknessOut)
def get_weak_points(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取薄弱能力提示"""
    diag = get_or_create_diagnosis(user_id, session)
    abilities = [
        ("理解", diag.understanding),
        ("记忆", diag.memory),
        ("计算", diag.calculation),
        ("应用", diag.application),
        ("分析", diag.analysis),
        ("创新", diag.innovation),
    ]
    # 按分数升序，取最低2个
    sorted_ab = sorted(abilities, key=lambda x: x[1])[:2]

    return WeaknessOut(
        abilities=[
            WeakAbility(name=name, score=score, level=get_level(score))
            for name, score in sorted_ab
        ]
    )


def get_level(score: int) -> str:
    if score >= 80:
        return "优秀"
    elif score >= 60:
        return "良好"
    elif score >= 40:
        return "一般"
    else:
        return "薄弱"


@router.get("/recommend-exercises", response_model=RecommendListOut)
def get_recommend(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取推荐练习"""
    diag = get_or_create_diagnosis(user_id, session)
    abilities = {
        "理解": diag.understanding,
        "记忆": diag.memory,
        "计算": diag.calculation,
        "应用": diag.application,
        "分析": diag.analysis,
        "创新": diag.innovation,
    }

    # 找最薄弱的两项
    sorted_ab = sorted(abilities.items(), key=lambda x: x[1])[:2]
    weak_names = [name for name, _ in sorted_ab]

    recommendations = []
    subject_map = {"理解": "语文", "记忆": "英语", "计算": "数学", "应用": "物理", "分析": "化学", "创新": "历史"}

    chapters = session.query(Chapter).limit(6).all()
    for i, (name, score) in enumerate(sorted_ab):
        if i < len(chapters):
            recommendations.append(RecommendOut(
                subject=subject_map.get(name, "通用"),
                chapter_id=chapters[i].id,
                reason=f"提升{name}能力",
            ))

    return RecommendListOut(recommendations=recommendations)


@router.get("/history", response_model=AbilityDiagnosisListOut)
def get_history(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取能力历史变化"""
    diagnoses = session.query(AbilityDiagnosis).filter(
        AbilityDiagnosis.user_id == user_id
    ).order_by(AbilityDiagnosis.created_at.desc()).limit(5).all()

    items = [
        AbilityDiagnosisOut(
            id=d.id,
            scores=get_scores_from_diagnosis(d),
            total_score=d.total_score,
            created_at=d.created_at.isoformat(),
        )
        for d in diagnoses
    ]

    return AbilityDiagnosisListOut(total=len(items), diagnoses=items)


@router.post("/rediagnosis", response_model=AbilityDiagnosisOut)
def rediagnosis(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """重新诊断"""
    # 删除旧的诊断记录
    session.query(AbilityDiagnosis).filter(
        AbilityDiagnosis.user_id == user_id
    ).delete()
    session.commit()

    # 创建新的诊断
    diag = get_or_create_diagnosis(user_id, session)
    return AbilityDiagnosisOut(
        id=diag.id,
        scores=get_scores_from_diagnosis(diag),
        total_score=diag.total_score,
        created_at=diag.created_at.isoformat(),
    )
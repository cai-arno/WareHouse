"""
家长端 API
GET  /api/v1/parent/children           - 获取绑定孩子列表
POST /api/v1/parent/bind              - 绑定孩子
GET  /api/v1/parent/children/{student_id}/progress     - 孩子学习进度
GET  /api/v1/parent/children/{student_id}/achievements - 孩子成就列表
GET  /api/v1/parent/children/{student_id}/wrong-answers - 孩子错题本
GET  /api/v1/parent/children/{student_id}/ability       - 孩子能力诊断
GET  /api/v1/parent/reports           - 学习报告列表
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from pydantic import BaseModel
from typing import Optional
from app.models.user import User, UserRole
from app.models.parent_child_binding import ParentChildBinding
from app.models.practice_record import PracticeRecord
from app.models.wrong_record import WrongRecord
from app.models.user_achievement import UserAchievement
from app.models.achievement import Achievement
from app.models.ability_diagnosis import AbilityDiagnosis
from app.models.question import Question
from app.models.chapter import Chapter
from app.api.v1.auth import get_current_user_id
from app.database import get_session

router = APIRouter(prefix="/parent", tags=["家长端"])


class ChildInfo(BaseModel):
    student_id: str
    nickname: str
    avatar_url: str
    bound_at: str


class ChildListOut(BaseModel):
    total: int
    children: list[ChildInfo]


class ChildProgressOut(BaseModel):
    student_id: str
    nickname: str
    total_practices: int
    total_correct: int
    avg_score: float
    achievements_count: int
    wrong_answers_count: int


class ChapterReport(BaseModel):
    chapter_id: str
    chapter_name: str
    total_practices: int
    correct_count: int
    avg_score: float


class StudentReport(BaseModel):
    student_id: str
    nickname: str
    total_practices: int
    total_correct: int
    avg_score: float
    chapters: list[ChapterReport]


class ReportsOut(BaseModel):
    total: int
    reports: list[StudentReport]


@router.get("/children", response_model=ChildListOut)
def list_children(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取绑定孩子列表"""
    bindings = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.status == "active"
        )
    ).all()

    children = []
    for b in bindings:
        student = session.get(User, b.student_id)
        if student:
            children.append(ChildInfo(
                student_id=student.id,
                nickname=student.nickname,
                avatar_url=student.avatar_url or "",
                bound_at=b.created_at.isoformat() if b.created_at else "",
            ))

    return ChildListOut(total=len(children), children=children)


@router.get("/reports", response_model=ReportsOut)
def get_reports(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取所有孩子的学习报告"""
    bindings = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.status == "active",
        )
    ).all()

    reports = []
    for b in bindings:
        student = session.get(User, b.student_id)
        if not student:
            continue

        # 获取该学生的所有练习记录
        records = session.exec(
            select(PracticeRecord).where(PracticeRecord.user_id == student.id)
        ).all()

        total_practices = len(records)
        total_correct = sum(r.correct for r in records)
        avg_score = sum(r.score for r in records) / total_practices if total_practices > 0 else 0

        # 按章节汇总
        chapter_stats = {}
        for r in records:
            if r.chapter_id not in chapter_stats:
                chapter = session.get(Chapter, r.chapter_id)
                chapter_stats[r.chapter_id] = {
                    "chapter_id": r.chapter_id,
                    "chapter_name": chapter.name if chapter else "",
                    "total_practices": 0,
                    "correct_count": 0,
                    "score_sum": 0,
                }
            chapter_stats[r.chapter_id]["total_practices"] += 1
            chapter_stats[r.chapter_id]["correct_count"] += r.correct
            chapter_stats[r.chapter_id]["score_sum"] += r.score

        chapters = []
        for ch in chapter_stats.values():
            ch_avg = ch["score_sum"] / ch["total_practices"] if ch["total_practices"] > 0 else 0
            chapters.append(ChapterReport(
                chapter_id=ch["chapter_id"],
                chapter_name=ch["chapter_name"],
                total_practices=ch["total_practices"],
                correct_count=ch["correct_count"],
                avg_score=round(ch_avg, 1),
            ))

        reports.append(StudentReport(
            student_id=student.id,
            nickname=student.nickname,
            total_practices=total_practices,
            total_correct=total_correct,
            avg_score=round(avg_score, 1),
            chapters=chapters,
        ))

    return ReportsOut(total=len(reports), reports=reports)


class BindRequest(BaseModel):
    student_phone: str


class BindResponse(BaseModel):
    status: str
    message: str
    child_id: Optional[str] = None


@router.post("/bind", response_model=BindResponse)
def bind_child(
    req: BindRequest,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """绑定孩子"""
    # 查找学生
    student = session.exec(
        select(User).where(User.phone == req.student_phone)
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="该手机号未注册")

    if student.role != UserRole.STUDENT:
        raise HTTPException(status_code=400, detail="该用户不是学生")

    # 检查是否已绑定
    existing = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.student_id == student.id,
            ParentChildBinding.status == "active",
        )
    ).first()

    if existing:
        return BindResponse(status="already_bound", message="已绑定该孩子", child_id=student.id)

    # 创建绑定
    binding = ParentChildBinding(
        id=f"bind-{student.id[:8]}",
        parent_id=user_id,
        student_id=student.id,
    )
    session.add(binding)
    session.commit()

    return BindResponse(status="ok", message="绑定成功", child_id=student.id)


@router.get("/children/{student_id}/progress", response_model=ChildProgressOut)
def get_child_progress(
    student_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取孩子学习进度"""
    # 验证绑定关系
    binding = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.student_id == student_id,
            ParentChildBinding.status == "active",
        )
    ).first()

    if not binding:
        raise HTTPException(status_code=403, detail="未绑定该孩子")

    student = session.get(User, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="孩子不存在")

    # 统计练习记录
    records = session.exec(
        select(PracticeRecord).where(PracticeRecord.user_id == student_id)
    ).all()

    total_practices = len(records)
    total_correct = sum(r.correct for r in records)
    avg_score = sum(r.score for r in records) / total_practices if total_practices > 0 else 0

    # 成就数
    achievements_count = session.exec(
        select(UserAchievement).where(UserAchievement.user_id == student_id)
    ).all().__len__()

    # 错题数
    wrong_count = session.exec(
        select(WrongRecord).where(
            WrongRecord.user_id == student_id,
            WrongRecord.is_reviewed == False,
        )
    ).all().__len__()

    return ChildProgressOut(
        student_id=student_id,
        nickname=student.nickname,
        total_practices=total_practices,
        total_correct=total_correct,
        avg_score=round(avg_score, 1),
        achievements_count=achievements_count,
        wrong_answers_count=wrong_count,
    )


@router.get("/children/{student_id}/achievements")
def get_child_achievements(
    student_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取孩子成就列表"""
    binding = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.student_id == student_id,
            ParentChildBinding.status == "active",
        )
    ).first()

    if not binding:
        raise HTTPException(status_code=403, detail="未绑定该孩子")

    user_achievements = session.exec(
        select(UserAchievement).where(UserAchievement.user_id == student_id)
    ).all()

    achievements = []
    for ua in user_achievements:
        a = session.get(Achievement, ua.achievement_id)
        if a:
            achievements.append({
                "id": a.id,
                "name": a.name,
                "description": a.description or "",
                "icon": a.icon or "",
                "unlocked_at": ua.unlocked_at.isoformat() if ua.unlocked_at else None,
            })

    return {"total": len(achievements), "achievements": achievements}


@router.get("/children/{student_id}/wrong-answers")
def get_child_wrong_answers(
    student_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取孩子错题本"""
    binding = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.student_id == student_id,
            ParentChildBinding.status == "active",
        )
    ).first()

    if not binding:
        raise HTTPException(status_code=403, detail="未绑定该孩子")

    wrong_records = session.exec(
        select(WrongRecord).where(
            WrongRecord.user_id == student_id,
            WrongRecord.is_reviewed == False,
        )
    ).all()

    results = []
    for wr in wrong_records:
        q = session.get(Question, wr.question_id)
        if q:
            chapter = session.get(Chapter, q.chapter_id)
            results.append({
                "question_id": wr.question_id,
                "content": q.content,
                "wrong_answer": wr.wrong_answer,
                "correct_answer": wr.correct_answer,
                "chapter_name": chapter.name if chapter else "",
                "reviewed": wr.is_reviewed,
            })

    return {"total": len(results), "wrong_questions": results}


@router.get("/children/{student_id}/ability")
def get_child_ability(
    student_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取孩子能力诊断"""
    binding = session.exec(
        select(ParentChildBinding).where(
            ParentChildBinding.parent_id == user_id,
            ParentChildBinding.student_id == student_id,
            ParentChildBinding.status == "active",
        )
    ).first()

    if not binding:
        raise HTTPException(status_code=403, detail="未绑定该孩子")

    diag = session.exec(
        select(AbilityDiagnosis).where(AbilityDiagnosis.user_id == student_id)
    ).first()

    if not diag:
        return {"status": "no_diagnosis", "message": "暂无能力诊断数据"}

    return {
        "understanding": diag.understanding,
        "memory": diag.memory,
        "calculation": diag.calculation,
        "application": diag.application,
        "analysis": diag.analysis,
        "innovation": diag.innovation,
        "total_score": diag.total_score,
        "created_at": diag.created_at.isoformat() if diag.created_at else None,
    }

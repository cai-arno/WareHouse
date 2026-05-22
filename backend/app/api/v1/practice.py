"""
练习接口（真实数据库）
POST /api/v1/practice/submit   - 提交练习，自动评分
GET  /api/v1/practice/history  - 答题历史
GET  /api/v1/practice/wrong-answers  - 错题本
POST /api/v1/practice/wrong-answers/{question_id}/review - 标记已复习
GET  /api/v1/practice/result/{practice_id} - 练习结果详情
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

from app.database import get_session
from app.models.question import Question
from app.models.chapter import Chapter
from app.models.user import User
from app.models.wrong_record import WrongRecord
from app.models.practice_record import PracticeRecord
from app.models.user_answer import UserAnswer
from app.api.v1.auth import get_current_user_id

router = APIRouter(prefix="/practice", tags=["练习"])


class AnswerItem(BaseModel):
    question_id: str
    answer: str  # 用户提交的答案


class PracticeSubmitRequest(BaseModel):
    chapter_id: str
    answers: List[AnswerItem]


class QuestionResult(BaseModel):
    question_id: str
    content: str
    user_answer: str
    correct_answer: str
    is_correct: bool
    analysis: str


class PracticeSubmitResponse(BaseModel):
    practice_id: str
    total: int
    correct: int
    score: float  # 百分比
    is_passed: bool
    results: List[QuestionResult]


@router.post("/submit", response_model=PracticeSubmitResponse)
def submit_practice(
    req: PracticeSubmitRequest,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """提交练习，自动评分"""
    # 验证章节是否存在
    chapter = session.get(Chapter, req.chapter_id)
    if not chapter:
        raise HTTPException(status_code=404, detail="该章节不存在")
    
    # 获取章节所有题目
    questions = session.query(Question).filter(Question.chapter_id == req.chapter_id).all()
    question_map = {q.id: q for q in questions}

    total = len(req.answers)
    correct = 0
    results = []

    for ans in req.answers:
        q = question_map.get(ans.question_id)
        if not q:
            continue

        is_correct = False
        # 评分：去除空格和中文标点后比较
        user_ans = str(ans.answer).strip().replace(" ", "").replace("，", ",").replace("。", ".")
        correct_ans = str(q.answer).strip().replace(" ", "").replace("，", ",").replace("。", ".")
        is_correct = user_ans == correct_ans

        if is_correct:
            correct += 1

        results.append(QuestionResult(
            question_id=q.id,
            content=q.content,
            user_answer=ans.answer,
            correct_answer=q.answer,
            is_correct=is_correct,
            analysis=q.analysis or ""
        ))

    score = (correct / total * 100) if total > 0 else 0
    is_passed = score >= 60

    practice_id = f"pr-{uuid.uuid4().hex[:12]}"

    # 保存练习记录
    record = PracticeRecord(
        id=practice_id,
        user_id=user_id,
        chapter_id=req.chapter_id,
        total=total,
        correct=correct,
        score=round(score, 1),
        is_passed=is_passed,
        submitted_at=datetime.utcnow(),
    )
    session.add(record)
    session.flush()  # 确保练习记录先写入

    # 保存用户答案和错题记录
    for ans in req.answers:
        q = question_map.get(ans.question_id)
        if not q:
            continue

        is_correct = ans.answer.strip().replace(" ", "").replace("，", ",").replace("。", ".") == q.answer.strip().replace(" ", "").replace("，", ",").replace("。", ".")

        # 保存用户答案
        user_answer = UserAnswer(
            id=str(uuid.uuid4()),
            user_id=user_id,
            question_id=ans.question_id,
            user_answer=ans.answer,
            is_correct=is_correct,
            answered_at=datetime.utcnow(),
        )
        session.add(user_answer)

        # 保存错题
        if not is_correct:
            existing_wrong = session.query(WrongRecord).filter(
                WrongRecord.user_id == user_id,
                WrongRecord.question_id == ans.question_id,
            ).first()
            if not existing_wrong:
                wrong_record = WrongRecord(
                    id=str(uuid.uuid4()),
                    user_id=user_id,
                    question_id=ans.question_id,
                    wrong_answer=ans.answer,
                    correct_answer=q.answer,
                    created_at=datetime.utcnow().isoformat(),
                )
                session.add(wrong_record)

    session.commit()

    return PracticeSubmitResponse(
        practice_id=practice_id,
        total=total,
        correct=correct,
        score=round(score, 1),
        is_passed=is_passed,
        results=results
    )


class PracticeHistoryItem(BaseModel):
    practice_id: str
    chapter_id: str
    chapter_name: str
    total: int
    correct: int
    score: float
    is_passed: bool
    submitted_at: str


class PracticeHistoryResponse(BaseModel):
    total: int
    history: List[PracticeHistoryItem]


@router.get("/history", response_model=PracticeHistoryResponse)
def get_history(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取答题历史"""
    records = session.query(PracticeRecord).filter(
        PracticeRecord.user_id == user_id
    ).order_by(PracticeRecord.submitted_at.desc()).all()

    chapter_map = {}
    history = []
    for r in records:
        if r.chapter_id not in chapter_map:
            chapter = session.get(Chapter, r.chapter_id)
            chapter_map[r.chapter_id] = chapter.name if chapter else ""

        history.append(PracticeHistoryItem(
            practice_id=r.id,
            chapter_id=r.chapter_id,
            chapter_name=chapter_map[r.chapter_id],
            total=r.total,
            correct=r.correct,
            score=r.score,
            is_passed=r.is_passed,
            submitted_at=r.submitted_at.isoformat() if r.submitted_at else "",
        ))

    return PracticeHistoryResponse(total=len(history), history=history)


class WrongAnswerItem(BaseModel):
    question_id: str
    chapter_id: str
    chapter_name: str
    content: str
    user_answer: str
    correct_answer: str
    analysis: str
    reviewed: bool


class WrongAnswersResponse(BaseModel):
    total: int
    wrong_questions: List[WrongAnswerItem]


@router.get("/wrong-answers", response_model=WrongAnswersResponse)
def get_wrong_answers(
    subject: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取错题本（支持按科目和时间筛选）"""
    # 查询用户的错题
    query = session.query(WrongRecord).filter(
        WrongRecord.user_id == user_id,
        WrongRecord.is_reviewed == False
    )

    # 按时间筛选
    if start_date:
        query = query.filter(WrongRecord.created_at >= start_date)
    if end_date:
        query = query.filter(WrongRecord.created_at <= end_date)

    wrong_records = query.all()

    # 获取题目详情
    results = []
    for wr in wrong_records:
        q = session.query(Question).filter(Question.id == wr.question_id).first()
        if q:
            chapter = session.query(Chapter).filter(Chapter.id == q.chapter_id).first()
            # 按科目筛选
            if subject and chapter and chapter.subject != subject:
                continue
            results.append(WrongAnswerItem(
                question_id=wr.question_id,
                chapter_id=q.chapter_id,
                chapter_name=chapter.name if chapter else "",
                content=q.content,
                user_answer=wr.wrong_answer,
                correct_answer=wr.correct_answer,
                analysis=q.analysis or "",
                reviewed=wr.is_reviewed
            ))

    return WrongAnswersResponse(total=len(results), wrong_questions=results)


class ReviewResponse(BaseModel):
    status: str
    message: str


@router.post("/wrong-answers/{question_id}/review", response_model=ReviewResponse)
def mark_reviewed(
    question_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """标记已复习"""
    wr = session.query(WrongRecord).filter(
        WrongRecord.user_id == user_id,
        WrongRecord.question_id == question_id
    ).first()
    if wr:
        wr.is_reviewed = True
        session.add(wr)
        session.commit()
        return ReviewResponse(status="ok", message="已标记复习")
    return ReviewResponse(status="ok", message="无需标记")


@router.get("/result/{practice_id}")
def get_result(
    practice_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取练习结果详情"""
    record = session.query(PracticeRecord).filter(
        PracticeRecord.id == practice_id,
        PracticeRecord.user_id == user_id,
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="练习记录不存在")

    chapter = session.get(Chapter, record.chapter_id)
    answers = session.query(UserAnswer).filter(
        UserAnswer.user_id == user_id,
    ).order_by(UserAnswer.answered_at.desc()).all()

    results = []
    for ans in answers[:record.total]:
        q = session.get(Question, ans.question_id)
        if q:
            results.append(QuestionResult(
                question_id=ans.question_id,
                content=q.content,
                user_answer=ans.user_answer,
                correct_answer=q.answer,
                is_correct=ans.is_correct,
                analysis=q.analysis or "",
            ))

    return PracticeSubmitResponse(
        practice_id=record.id,
        total=record.total,
        correct=record.correct,
        score=record.score,
        is_passed=record.is_passed,
        results=results,
    )

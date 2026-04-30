"""
题库接口（真实数据库）
GET  /api/v1/questions
GET  /api/v1/questions/{id}
GET  /api/v1/questions/chapters
GET  /api/v1/questions/chapters/list
"""
from fastapi import APIRouter, HTTPException, Query, Depends
from sqlmodel import Session, select
from app.schemas.question import QuestionOut, QuestionListOut, ChapterOut, QuestionOptionOut
from app.models.question import Question, QuestionOption
from app.models.chapter import Chapter
from app.database import get_session

router = APIRouter(prefix="/questions", tags=["题库"])


@router.get("", response_model=QuestionListOut)
def list_questions(
    chapter_id: str | None = Query(None),
    difficulty: int | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    session: Session = Depends(get_session),
):
    """题目列表"""
    query = select(Question)
    if chapter_id:
        query = query.where(Question.chapter_id == chapter_id)
    if difficulty:
        query = query.where(Question.difficulty == difficulty)

    total = session.exec(select(Question)).all().__len__()
    query = query.offset((page - 1) * page_size).limit(page_size)
    questions = session.exec(query).all()

    result = []
    for q in questions:
        options = session.exec(
            select(QuestionOption).where(QuestionOption.question_id == q.id)
        ).all()
        result.append(QuestionOut(
            id=q.id,
            content=q.content,
            answer=q.answer,
            analysis=q.analysis,
            difficulty=q.difficulty,
            question_type=q.question_type.value if hasattr(q.question_type, 'value') else q.question_type,
            source=q.source,
            source_year=q.source_year,
            score=q.score,
            chapter_id=q.chapter_id,
            options=[QuestionOptionOut.model_validate(o) for o in options],
        ))

    return QuestionListOut(total=total, questions=result)


@router.get("/{question_id}", response_model=QuestionOut)
def get_question(question_id: str, session: Session = Depends(get_session)):
    """题目详情"""
    q = session.get(Question, question_id)
    if not q:
        raise HTTPException(status_code=404, detail="题目不存在")

    options = session.exec(
        select(QuestionOption).where(QuestionOption.question_id == q.id)
    ).all()

    return QuestionOut(
        id=q.id,
        content=q.content,
        answer=q.answer,
        analysis=q.analysis,
        difficulty=q.difficulty,
        question_type=q.question_type.value if hasattr(q.question_type, 'value') else q.question_type,
        source=q.source,
        source_year=q.source_year,
        score=q.score,
        chapter_id=q.chapter_id,
        options=[QuestionOptionOut.model_validate(o) for o in options],
    )


@router.get("/chapters")
def list_chapters(session: Session = Depends(get_session)):
    """章节列表"""
    chapters = session.exec(select(Chapter).order_by(Chapter.grade, Chapter.order_index)).all()
    return {
        "total": len(chapters),
        "chapters": [ChapterOut.model_validate(c) for c in chapters],
    }


@router.get("/chapters/list")
def list_chapters_alias(session: Session = Depends(get_session)):
    """章节列表（别名，兼容旧路径）"""
    return list_chapters(session)

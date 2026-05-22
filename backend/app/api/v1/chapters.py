"""
章节接口
GET /api/v1/chapters
GET /api/v1/chapters/list
"""
from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.schemas.question import ChapterOut
from app.models.chapter import Chapter
from app.database import get_session

router = APIRouter(tags=["章节"])


@router.get("")
def list_chapters(session: Session = Depends(get_session)):
    """章节列表"""
    chapters = session.exec(select(Chapter).order_by(Chapter.grade, Chapter.order_index)).all()
    return {
        "total": len(chapters),
        "chapters": [ChapterOut.model_validate(c) for c in chapters],
    }


@router.get("/list")
def list_chapters_alias(session: Session = Depends(get_session)):
    """章节列表（别名，兼容旧路径）"""
    return list_chapters(session)
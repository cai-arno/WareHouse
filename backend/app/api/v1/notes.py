"""
笔记工具 API
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
import uuid
import random
import string

from app.database import get_session
from app.models.note import Note
from app.schemas.note import (
    NoteCreateIn,
    NoteUpdateIn,
    NoteOut,
    NoteListOut,
    NoteTemplateOut,
    ShareOut,
)
from app.api.v1.auth import get_current_user_id

router = APIRouter(prefix="/notes", tags=["笔记工具"])


def generate_share_code() -> str:
    """生成随机分享码"""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(8))


def note_to_out(n: Note) -> NoteOut:
    content = None
    if n.content:
        try:
            import json
            content = json.loads(n.content)
        except:
            content = n.content
    return NoteOut(
        id=n.id,
        title=n.title,
        content=content,
        template_type=n.template_type,
        share_code=n.share_code,
        is_shared=n.is_shared,
        created_at=n.created_at.isoformat(),
        updated_at=n.updated_at.isoformat(),
    )


@router.get("/templates", response_model=list[NoteTemplateOut])
def get_templates():
    """获取笔记模板列表"""
    return [
        NoteTemplateOut(type="cornell", name="康奈尔笔记", description="左侧记录提示词，右侧记录内容，底部总结"),
        NoteTemplateOut(type="mindmap", name="思维导图", description="中心主题发散，展开相关知识点"),
        NoteTemplateOut(type="outline", name="大纲笔记", description="层级分明的结构化笔记"),
        NoteTemplateOut(type="summary", name="总结笔记", description="以问答形式整理知识点"),
        NoteTemplateOut(type="draft", name="草稿纸", description="自由形式的随手笔记"),
    ]


@router.get("", response_model=NoteListOut)
def list_notes(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取笔记列表"""
    total = session.query(Note).filter(Note.user_id == user_id).count()
    notes = session.query(Note).filter(
        Note.user_id == user_id
    ).order_by(Note.updated_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

    return NoteListOut(total=total, notes=[note_to_out(n) for n in notes])


@router.post("", response_model=NoteOut)
def create_note(
    req: NoteCreateIn,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """创建笔记"""
    import json
    content = None
    if req.content:
        if isinstance(req.content, dict):
            content = json.dumps(req.content, ensure_ascii=False)
        else:
            content = str(req.content)

    note = Note(
        user_id=user_id,
        title=req.title,
        template_type=req.template_type,
        content=content,
    )
    session.add(note)
    session.commit()
    session.refresh(note)
    return note_to_out(note)


@router.get("/{note_id}", response_model=NoteOut)
def get_note(
    note_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """获取笔记详情"""
    note = session.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user_id
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")
    return note_to_out(note)


@router.put("/{note_id}", response_model=NoteOut)
def update_note(
    note_id: str,
    req: NoteUpdateIn,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """更新笔记"""
    note = session.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user_id
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")

    if req.title is not None:
        note.title = req.title
    if req.content is not None:
        import json
        if isinstance(req.content, dict):
            note.content = json.dumps(req.content, ensure_ascii=False)
        else:
            note.content = str(req.content)

    from datetime import datetime
    note.updated_at = datetime.utcnow()
    session.add(note)
    session.commit()
    session.refresh(note)
    return note_to_out(note)


@router.delete("/{note_id}")
def delete_note(
    note_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """删除笔记"""
    note = session.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user_id
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")

    session.delete(note)
    session.commit()
    return {"status": "ok"}


@router.post("/{note_id}/share", response_model=ShareOut)
def share_note(
    note_id: str,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """分享笔记"""
    note = session.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user_id
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")

    if not note.share_code:
        note.share_code = generate_share_code()
        note.is_shared = True
        session.add(note)
        session.commit()

    share_url = f"/api/v1/notes/share/{note.share_code}"
    return ShareOut(share_code=note.share_code, share_url=share_url)


@router.get("/share/{share_code}", response_model=NoteOut)
def get_shared_note(share_code: str, session: Session = Depends(get_session)):
    """通过分享码获取笔记（公开接口）"""
    note = session.query(Note).filter(
        Note.share_code == share_code,
        Note.is_shared == True
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="分享笔记不存在或已取消分享")
    return note_to_out(note)
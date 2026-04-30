"""
笔记 Pydantic 模型
"""
from pydantic import BaseModel
from typing import Optional


class NoteCreateIn(BaseModel):
    title: str
    template_type: str
    content: Optional[dict] = None


class NoteUpdateIn(BaseModel):
    title: Optional[str] = None
    content: Optional[dict] = None


class NoteOut(BaseModel):
    id: str
    title: str
    content: Optional[dict]
    template_type: str
    share_code: Optional[str]
    is_shared: bool
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


class NoteListOut(BaseModel):
    total: int
    notes: list[NoteOut]


class NoteTemplateOut(BaseModel):
    type: str
    name: str
    description: str


class ShareOut(BaseModel):
    share_code: str
    share_url: str
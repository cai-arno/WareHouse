"""
题库接口（真实数据库）
GET  /api/v1/questions
GET  /api/v1/questions/{id}
GET  /api/v1/questions/chapters
GET  /api/v1/questions/chapters/list
"""
from fastapi import APIRouter, HTTPException, Query, Depends
from sqlalchemy import func
from sqlmodel import Session, select
from app.schemas.question import QuestionOut, QuestionListOut, ChapterOut, QuestionOptionOut
from app.models.question import Question
from app.models.question_option import QuestionOption
from app.models.chapter import Chapter
from app.database import get_session

router = APIRouter(prefix="/questions", tags=["题库"])


@router.get("", response_model=QuestionListOut)
def list_questions(
    chapter_id: str | None = Query(None),
    difficulty: int | None = Query(None),
    question_type: str | None = Query(None),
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
    if question_type:
        query = query.where(Question.question_type == question_type)

    total_query = select(Question)
    if chapter_id:
        total_query = total_query.where(Question.chapter_id == chapter_id)
    if difficulty:
        total_query = total_query.where(Question.difficulty == difficulty)
    if question_type:
        total_query = total_query.where(Question.question_type == question_type)
    # 过滤不完整的选择题（数据质量临时方案）
    choice_types = ['single_choice', 'multiple_choice', 'true_false']
    if question_type in choice_types:
        # 只返回有完整选项格式的题目：包含"）。A."格式
        query = query.where(Question.content.contains('）。A.'))
        total_query = total_query.where(Question.content.contains('）。A.'))
    elif question_type is None:
        # 默认过滤：选择题类型排除不完整格式
        query = query.where(
            (Question.question_type.notin_(choice_types)) |
            (Question.content.contains('）。A.'))
        )
        total_query = total_query.where(
            (Question.question_type.notin_(choice_types)) |
            (Question.content.contains('）。A.'))
        )

    total = session.exec(total_query).all().__len__()
    query = query.order_by(func.random()).offset((page - 1) * page_size).limit(page_size)
    questions = session.exec(query).all()

    result = []
    for q in questions:
        options = session.exec(
            select(QuestionOption).where(QuestionOption.question_id == q.id)
        ).all()
        
        # 处理content：分离题干和选项
        content = q.content
        separator_pos = content.find('）。')
        if separator_pos == -1:
            separator_pos = content.find(')')
        question_stem = content[:separator_pos + 1] if separator_pos != -1 else content
        
        # 解析选项（从content中）
        parsed_options = []
        if separator_pos != -1:
            options_part = content[separator_pos + 1:].strip().lstrip('。')
            if options_part:
                import re
                parts = options_part.split('  ')
                first_letter = None
                letters = ['A', 'B', 'C', 'D']
                next_letter_idx = None
                
                for part in parts:
                    part = part.strip()
                    if not part:
                        continue
                    m = re.match(r'^([A-D])\.\s*(.+)$', part)
                    if m:
                        first_letter = m.group(1)
                        first_idx = letters.index(first_letter)
                        next_letter_idx = first_idx + 1
                        parsed_options.append({'key': m.group(1), 'value': m.group(2).strip()})
                    elif first_letter and next_letter_idx is not None:
                        if next_letter_idx < 4:
                            next_key = letters[next_letter_idx]
                            parsed_options.append({'key': next_key, 'value': part})
                            next_letter_idx += 1
        
        # 如果数据库options为空但解析到了选项，用解析结果
        if not options and parsed_options:
            for po in parsed_options:
                opt_out = QuestionOptionOut(
                    option_label=po['key'],
                    option_content=po['value']
                )
                options.append(opt_out)
        
        result.append(QuestionOut(
            id=q.id,
            content=question_stem,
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

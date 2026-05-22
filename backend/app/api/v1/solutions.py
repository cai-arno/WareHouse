"""
解题思路库 API
GET  /api/v1/solutions                    - 解题思路列表
GET  /api/v1/solutions/{solution_id}      - 解题思路详情
POST /api/v1/solutions                    - 创建解题思路
GET  /api/v1/solutions/question/{question_id} - 获取题目的解题思路
"""
from typing import Optional, Union
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from pydantic import BaseModel

from app.database import get_session
from app.models.solution import Solution
from app.models.question import Question
from app.api.v1.auth import get_current_user_id

router = APIRouter(prefix="/solutions", tags=["解题思路库"])


class SolutionOut(BaseModel):
    id: str
    question_id: str
    title: str
    content: str
    approach: str
    step_by_step: Optional[str] = None
    key_point: Optional[str] = None
    difficulty: int = 1
    view_count: int = 0
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class SolutionListOut(BaseModel):
    total: int
    solutions: list[SolutionOut]


class SolutionCreateIn(BaseModel):
    question_id: str
    title: str
    content: str
    approach: str = "general"
    step_by_step: Optional[str] = None
    key_point: Optional[str] = None
    difficulty: int = 1


def _to_str(val: Optional[Union[str, datetime]]) -> Optional[str]:
    if val is None:
        return None
    if isinstance(val, datetime):
        return val.isoformat()
    return str(val)


def _solution_to_out(s: Solution) -> SolutionOut:
    """Convert SQLModel Solution to SolutionOut dict"""
    return SolutionOut(
        id=s.id,
        question_id=s.question_id,
        title=s.title,
        content=s.content,
        approach=s.approach,
        step_by_step=s.step_by_step,
        key_point=s.key_point,
        difficulty=s.difficulty or 1,
        view_count=s.view_count or 0,
        created_at=_to_str(s.created_at),
        updated_at=_to_str(s.updated_at),
    )


@router.get("", response_model=SolutionListOut)
def list_solutions(
    question_id: Optional[str] = Query(None),
    approach: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    session: Session = Depends(get_session),
):
    """解题思路列表"""
    query = select(Solution)
    if question_id:
        query = query.where(Solution.question_id == question_id)
    if approach:
        query = query.where(Solution.approach == approach)

    total = session.exec(query).all().__len__()
    query = query.offset((page - 1) * page_size).limit(page_size)
    solutions = session.exec(query).all()

    return SolutionListOut(
        total=total,
        solutions=[_solution_to_out(s) for s in solutions]
    )


@router.get("/{solution_id}", response_model=SolutionOut)
def get_solution(solution_id: str, session: Session = Depends(get_session)):
    """获取解题思路详情"""
    solution = session.get(Solution, solution_id)
    if not solution:
        raise HTTPException(status_code=404, detail="解题思路不存在")
    
    # 增加查看次数
    solution.view_count += 1
    session.add(solution)
    session.commit()
    
    return _solution_to_out(solution)


@router.post("", response_model=SolutionOut)
def create_solution(
    data: SolutionCreateIn,
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
):
    """创建解题思路"""
    import uuid
    now = datetime.now()
    solution = Solution(
        id=f"sol-{uuid.uuid4().hex[:12]}",
        question_id=data.question_id,
        title=data.title,
        content=data.content,
        approach=data.approach,
        step_by_step=data.step_by_step,
        key_point=data.key_point,
        difficulty=data.difficulty,
        view_count=0,
        created_at=now,
        updated_at=now,
    )
    session.add(solution)
    session.commit()
    session.refresh(solution)
    return _solution_to_out(solution)


@router.get("/question/{question_id}", response_model=SolutionListOut)
def get_solutions_by_question(
    question_id: str,
    session: Session = Depends(get_session),
):
    """获取题目的所有解题思路"""
    query = select(Solution).where(Solution.question_id == question_id)
    solutions = session.exec(query).all()
    return SolutionListOut(total=len(solutions), solutions=[_solution_to_out(s) for s in solutions])

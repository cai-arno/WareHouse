"""
认证接口（真实数据库 + 真实 JWT）
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/users/me
"""
import uuid
from datetime import datetime, timedelta
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import bcrypt
from jose import jwt, JWTError
from sqlmodel import Session, select
from app.schemas.auth import RegisterRequest, LoginRequest, AuthResponse, UserInfo
from app.models.user import User, UserRole
from app.config import get_settings
from app.database import get_session

router = APIRouter(prefix="/auth", tags=["认证"])
settings = get_settings()

security = HTTPBearer(auto_error=False)


def _create_token(user_id: str) -> str:
    """生成真实 JWT token"""
    payload = {
        "sub": user_id,
        "exp": datetime.utcnow() + timedelta(days=7),
        "iat": datetime.utcnow(),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def _verify_token(token: str) -> str | None:
    """验证 JWT，返回 user_id 或 None"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload.get("sub")
    except JWTError:
        return None


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """从 Authorization header 提取 user_id"""
    if not credentials:
        raise HTTPException(status_code=401, detail="未登录")
    user_id = _verify_token(credentials.credentials)
    if not user_id:
        raise HTTPException(status_code=401, detail="Token 无效或已过期")
    return user_id


@router.post("/register", response_model=AuthResponse)
def register(req: RegisterRequest, session: Session = Depends(get_session)):
    """注册"""
    existing = session.exec(
        select(User).where(User.phone == req.phone)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="手机号已注册")

    user = User(
        id=str(uuid.uuid4()),
        phone=req.phone,
        password_hash=bcrypt.hashpw(req.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        role=UserRole(req.role) if req.role in ["student", "parent"] else UserRole.STUDENT,
        nickname=f"用户{req.phone[-4:]}",
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return AuthResponse(
        access_token=_create_token(user.id),
        user_id=user.id,
        role=user.role.value,
    )


@router.post("/login", response_model=AuthResponse)
def login(req: LoginRequest, session: Session = Depends(get_session)):
    """登录"""
    user = session.exec(
        select(User).where(User.phone == req.phone)
    ).first()

    if not user or not bcrypt.checkpw(req.password.encode('utf-8'), user.password_hash.encode('utf-8')):
        raise HTTPException(status_code=401, detail="手机号或密码错误")

    return AuthResponse(
        access_token=_create_token(user.id),
        user_id=user.id,
        role=user.role.value,
    )


@router.get("/me", response_model=UserInfo)
def get_me(session: Session = Depends(get_session), user_id: str = Depends(get_current_user_id)):
    """获取当前用户信息"""
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    return UserInfo(
        id=user.id,
        phone=user.phone,
        role=user.role.value,
        nickname=user.nickname,
        avatar_url=user.avatar_url or "",
    )

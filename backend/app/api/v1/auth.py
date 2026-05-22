"""
认证接口（真实数据库 + 真实 JWT）
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/users/me
"""
import os
import uuid
import random
from datetime import datetime, timedelta
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import bcrypt
from jose import jwt, JWTError
from sqlmodel import Session, select
from app.schemas.auth import RegisterRequest, LoginRequest, AuthResponse, UserInfo, OAuthProvidersResponse, OAuthAuthorizeResponse, OAuthCallbackResponse, OAuthProvider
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
    # 验证密码确认
    if req.password != req.password_confirm:
        raise HTTPException(status_code=400, detail="两次密码输入不一致")

    existing = session.exec(
        select(User).where(User.phone == req.phone)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="手机号已注册")

    # 验证角色
    if req.role not in ["student", "parent"]:
        raise HTTPException(status_code=400, detail="角色必须是 student 或 parent")

    user = User(
        id=str(uuid.uuid4()),
        phone=req.phone,
        password_hash=bcrypt.hashpw(req.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8'),
        role=UserRole(req.role),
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

    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")

    if not bcrypt.checkpw(req.password.encode('utf-8'), user.password_hash.encode('utf-8')):
        raise HTTPException(status_code=401, detail="密码错误")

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


@router.post("/logout")
def logout(user_id: str = Depends(get_current_user_id)):
    """登出（客户端删除 token 即可）"""
    return {"status": "ok", "message": "已退出登录"}


# 简单验证码存储（生产环境应用 Redis）
_captcha_store = {}

@router.get("/captcha")
def get_captcha():
    """获取验证码"""
    code = str(random.randint(100000, 999999))
    captcha_id = "cap-" + code
    _captcha_store[captcha_id] = code
    # 实际项目中应发送短信/邮件，这里仅返回 code 用于测试
    return {"captcha_id": captcha_id, "captcha_code": code}


@router.post("/captcha/verify")
def verify_captcha(captcha_id: str, captcha_code: str):
    """验证验证码"""
    stored = _captcha_store.get(captcha_id)
    if stored and stored == captcha_code:
        del _captcha_store[captcha_id]
        return {"status": "ok", "message": "验证成功"}
    raise HTTPException(status_code=400, detail="验证码错误")


# ==================== OAuth 第三方登录 ====================

SUPPORTED_PROVIDERS = {
    "google": {
        "name": "google",
        "display_name": "Google",
        "icon": "google",
        "client_id": os.getenv("GOOGLE_CLIENT_ID", "mock-google-client-id"),
        "client_secret": os.getenv("GOOGLE_CLIENT_SECRET", "mock-google-client-secret"),
        "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth",
        "token_url": "https://oauth2.googleapis.com/token",
        "userinfo_url": "https://www.googleapis.com/oauth2/v2/userinfo",
    },
    "github": {
        "name": "github",
        "display_name": "GitHub",
        "icon": "github",
        "client_id": os.getenv("GITHUB_CLIENT_ID", "mock-github-client-id"),
        "client_secret": os.getenv("GITHUB_CLIENT_SECRET", "mock-github-client-secret"),
        "authorize_url": "https://github.com/login/oauth/authorize",
        "token_url": "https://github.com/login/oauth/access_token",
        "userinfo_url": "https://api.github.com/user",
    },
}

import os


@router.get("/oauth/providers", response_model=OAuthProvidersResponse)
def get_oauth_providers():
    """返回支持的 OAuth 提供商列表"""
    providers = [
        OAuthProvider(
            name=p["name"],
            display_name=p["display_name"],
            icon=p["icon"],
        )
        for p in SUPPORTED_PROVIDERS.values()
    ]
    return OAuthProvidersResponse(providers=providers)


@router.get("/oauth/{provider}/authorize", response_model=OAuthAuthorizeResponse)
def oauth_authorize(provider: str):
    """获取 OAuth 授权跳转 URL"""
    if provider not in SUPPORTED_PROVIDERS:
        raise HTTPException(status_code=400, detail=f"不支持的 OAuth 提供商: {provider}")

    config = SUPPORTED_PROVIDERS[provider]
    # 模拟授权 URL（实际项目中需构建完整的 OAuth 授权 URL）
    redirect_uri = f"http://localhost:8000/api/v1/auth/oauth/{provider}/callback"
    authorization_url = (
        f"{config['authorize_url']}"
        f"?client_id={config['client_id']}"
        f"&redirect_uri={redirect_uri}"
        f"&response_type=code"
        f"&scope=read:user user:email"
    )
    return OAuthAuthorizeResponse(authorization_url=authorization_url)


@router.get("/oauth/{provider}/callback", response_model=OAuthCallbackResponse)
def oauth_callback(provider: str, code: str | None = None, session: Session = Depends(get_session)):
    """
    OAuth 回调处理
    1. 用 code 换取 access_token（模拟实现）
    2. 用 access_token 获取用户信息（模拟实现）
    3. 创建或更新本地用户，返回 JWT token
    """
    if provider not in SUPPORTED_PROVIDERS:
        raise HTTPException(status_code=400, detail=f"不支持的 OAuth 提供商: {provider}")

    if not code:
        raise HTTPException(status_code=400, detail="缺少 code 参数")

    # 模拟用户信息（实际项目中应调用第三方 API 获取真实用户信息）
    mock_user_info = {
        "google": {
            "oauth_id": f"google_{code[:8]}",
            "email": f"user_{code[:8]}@gmail.com",
            "nickname": f"GoogleUser{code[:4]}",
            "avatar_url": "https://via.placeholder.com/150",
        },
        "github": {
            "oauth_id": f"github_{code[:8]}",
            "email": f"user_{code[:8]}@github.com",
            "nickname": f"GitHubUser{code[:4]}",
            "avatar_url": "https://via.placeholder.com/150",
        },
    }

    user_info = mock_user_info.get(provider, mock_user_info["google"])

    # 查找或创建用户
    oauth_id_field = f"{provider}_id"
    user = session.exec(
        select(User).where(getattr(User, oauth_id_field) == user_info["oauth_id"])
    ).first()

    if not user:
        # 创建新用户
        user = User(
            id=str(uuid.uuid4()),
            nickname=user_info["nickname"],
            avatar_url=user_info["avatar_url"],
            role=UserRole.STUDENT,
        )
        setattr(user, oauth_id_field, user_info["oauth_id"])
        session.add(user)
        session.commit()
        session.refresh(user)
    else:
        # 更新用户信息
        user.nickname = user_info["nickname"]
        user.avatar_url = user_info["avatar_url"]
        session.add(user)
        session.commit()
        session.refresh(user)

    return OAuthCallbackResponse(
        access_token=_create_token(user.id),
        user_id=user.id,
        role=user.role.value,
    )

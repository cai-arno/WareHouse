"""
数据库连接（SQLModel + PostgreSQL）
"""
from sqlmodel import create_engine, Session, SQLModel
from app.config import get_settings

settings = get_settings()

# 同步引擎（用于 Alembic 迁移和 API）
sync_engine = create_engine(
    settings.SYNC_DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)


def get_session():
    """FastAPI 依赖注入：获取数据库会话"""
    with Session(sync_engine) as session:
        yield session
